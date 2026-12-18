import type { ExportSectionSelection } from './studyBookText';
import { buildStudyBookBlocks } from './studyBookText';

export interface CreatedGoogleDoc {
  documentId: string;
  title: string;
  url: string;
  createdAt: string;
  characterCount: number;
}

const DOCS_API_BASE = 'https://docs.googleapis.com/v1/documents';

async function docsFetch(url: string, accessToken: string, init: RequestInit = {}) {
  const res = await fetch(url, {
    ...init,
    headers: {
      Authorization: `Bearer ${accessToken}`,
      'Content-Type': 'application/json',
      ...(init.headers || {}),
    },
  });
  if (res.status === 401) {
    const err = new Error('نشست Google منقضی شده است. لطفاً دوباره وارد شوید.');
    (err as Error & { status?: number }).status = 401;
    throw err;
  }
  if (!res.ok) {
    const body = await res.text().catch(() => '');
    throw new Error(`خطا در ارتباط با Google Docs (${res.status}): ${body || res.statusText}`);
  }
  return res.json();
}

function buildInsertRequests(blocks: ReturnType<typeof buildStudyBookBlocks>) {
  // Build full text and style ranges starting at index 1 (Google Docs body start).
  let fullText = '';
  const styleRanges: { start: number; end: number; heading?: string }[] = [];

  for (const b of blocks) {
    const line = `${b.text}\n`;
    const start = 1 + fullText.length;
    const end = start + line.length;
    fullText += line;
    styleRanges.push({ start, end, heading: b.heading });
  }

  return { fullText, styleRanges };
}

export async function createPhysicsGoogleDoc(
  accessToken: string,
  title: string,
  selection: ExportSectionSelection
): Promise<CreatedGoogleDoc> {
  const blocks = buildStudyBookBlocks(selection);
  const { fullText, styleRanges } = buildInsertRequests(blocks);

  // 1) Create empty document
  const created = await docsFetch(DOCS_API_BASE, accessToken, {
    method: 'POST',
    body: JSON.stringify({ title }),
  });

  const documentId = String(created.documentId);

  // 2) Insert text in chunks to stay comfortably under Google Docs request limits
  const CHUNK_SIZE = 18000;
  let cursor = 1;
  for (let i = 0; i < fullText.length; i += CHUNK_SIZE) {
    const chunk = fullText.slice(i, i + CHUNK_SIZE);
    await docsFetch(`${DOCS_API_BASE}/${documentId}:batchUpdate`, accessToken, {
      method: 'POST',
      body: JSON.stringify({
        requests: [
          {
            insertText: {
              location: { index: cursor },
              text: chunk,
            },
          },
        ],
      }),
    });
    cursor += chunk.length;
  }

  // 3) Apply paragraph RTL direction and heading styles in batches
  const styleRequests: Record<string, unknown>[] = [
    {
      updateParagraphStyle: {
        range: { startIndex: 1, endIndex: Math.max(2, cursor - 1) },
        paragraphStyle: {
          direction: 'RIGHT_TO_LEFT',
          alignment: 'START',
          lineSpacing: 130,
        },
        fields: 'direction,alignment,lineSpacing',
      },
    },
  ];

  for (const r of styleRanges) {
    if (r.heading && r.end > r.start) {
      styleRequests.push({
        updateParagraphStyle: {
          range: { startIndex: r.start, endIndex: r.end },
          paragraphStyle: {
            namedStyleType: r.heading,
            direction: 'RIGHT_TO_LEFT',
          },
          fields: 'namedStyleType,direction',
        },
      });
    }
  }

  const REQ_BATCH = 80;
  for (let i = 0; i < styleRequests.length; i += REQ_BATCH) {
    await docsFetch(`${DOCS_API_BASE}/${documentId}:batchUpdate`, accessToken, {
      method: 'POST',
      body: JSON.stringify({ requests: styleRequests.slice(i, i + REQ_BATCH) }),
    });
  }

  return {
    documentId,
    title,
    url: `https://docs.google.com/document/d/${documentId}/edit`,
    createdAt: new Date().toLocaleTimeString('fa-IR', { hour: '2-digit', minute: '2-digit' }),
    characterCount: fullText.length,
  };
}

export async function appendSummaryToExistingGoogleDoc(
  accessToken: string,
  documentId: string,
  heading: string,
  bodyText: string
): Promise<void> {
  const doc = await docsFetch(`${DOCS_API_BASE}/${documentId}`, accessToken);
  const content: { endIndex?: number }[] = doc.body?.content || [];
  const lastElement = content[content.length - 1];
  const insertIndex = Math.max(1, (lastElement?.endIndex || 2) - 1);

  const textToInsert = `\n\n${heading}\n${bodyText}\n`;
  await docsFetch(`${DOCS_API_BASE}/${documentId}:batchUpdate`, accessToken, {
    method: 'POST',
    body: JSON.stringify({
      requests: [
        {
          insertText: {
            location: { index: insertIndex },
            text: textToInsert,
          },
        },
        {
          updateParagraphStyle: {
            range: { startIndex: insertIndex, endIndex: insertIndex + textToInsert.length },
            paragraphStyle: { direction: 'RIGHT_TO_LEFT' },
            fields: 'direction',
          },
        },
      ],
    }),
  });
}

export async function readGoogleDocTitle(
  accessToken: string,
  documentId: string
): Promise<{ documentId: string; title: string; url: string }> {
  const doc = await docsFetch(`${DOCS_API_BASE}/${documentId}?fields=documentId,title`, accessToken);
  return {
    documentId: String(doc.documentId),
    title: String(doc.title || 'سند بدون عنوان'),
    url: `https://docs.google.com/document/d/${doc.documentId}/edit`,
  };
}
