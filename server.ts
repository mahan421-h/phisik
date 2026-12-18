import dotenv from 'dotenv';
import express from 'express';
import fs from 'fs';
import multer from 'multer';
import os from 'os';
import path from 'path';
import { GoogleGenAI } from '@google/genai';

dotenv.config();

const app = express();
const PORT = Number(process.env.PORT || 3000);
const isProduction = process.env.NODE_ENV === 'production';

app.use(express.json({ limit: '25mb' }));

const upload = multer({
  storage: multer.memoryStorage(),
  limits: { fileSize: 25 * 1024 * 1024 },
});

const SUPPORTED_MIME_MAP: Record<string, string> = {
  '.pdf': 'application/pdf',
  '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  '.doc': 'application/msword',
  '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  '.xls': 'application/vnd.ms-excel',
  '.pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
  '.ppt': 'application/vnd.ms-powerpoint',
  '.txt': 'text/plain',
  '.csv': 'text/csv',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
};

function getGeminiClient(): GoogleGenAI {
  const apiKey = process.env.GEMINI_API_KEY;
  if (!apiKey) {
    throw new Error('GEMINI_API_KEY is not configured on the server.');
  }
  return new GoogleGenAI({
    apiKey,
    httpOptions: { headers: { 'User-Agent': 'aistudio-build' } },
  });
}

function resolveMimeType(fileName: string, providedMime?: string): string {
  const ext = path.extname(fileName || '').toLowerCase();
  if (SUPPORTED_MIME_MAP[ext]) {
    return SUPPORTED_MIME_MAP[ext];
  }
  if (providedMime && providedMime !== 'application/octet-stream') {
    return providedMime;
  }
  return 'application/pdf';
}

function getBlockType(mimeType: string): 'image' | 'document' {
  return mimeType.startsWith('image/') ? 'image' : 'document';
}

type MediaOrTextPart =
  | { type: 'document'; mime_type?: string; data?: string; uri?: string }
  | { type: 'image'; mime_type?: string; data?: string; uri?: string }
  | { type: 'text'; text: string };

async function prepareInputPart(
  ai: GoogleGenAI,
  buffer: Buffer,
  fileName: string,
  mimeType: string
): Promise<{ part: MediaOrTextPart; tempPath?: string; uploadedFileName?: string }> {
  const INLINE_THRESHOLD_BYTES = 16 * 1024 * 1024;
  if (buffer.length <= INLINE_THRESHOLD_BYTES) {
    return {
      part: {
        type: getBlockType(mimeType),
        mime_type: mimeType,
        data: buffer.toString('base64'),
      },
    };
  }

  // Large files use the Files API
  const safeName = fileName.replace(/[^a-zA-Z0-9._-]/g, '_') || 'upload.bin';
  const tempPath = path.join(os.tmpdir(), `doc_${Date.now()}_${safeName}`);
  fs.writeFileSync(tempPath, buffer);
  const uploaded = await ai.files.upload({
    file: tempPath,
    config: { mimeType, displayName: fileName },
  });
  return {
    part: {
      type: getBlockType(mimeType),
      mime_type: mimeType,
      uri: uploaded.uri,
    },
    tempPath,
    uploadedFileName: uploaded.name,
  };
}

app.get('/api/health', (_req, res) => {
  res.json({ ok: true, service: 'physics-chapter-9-studio' });
});

app.get('/api/download-pdf', (_req, res) => {
  const candidates = [
    path.resolve(process.cwd(), 'public', 'fasl9-physics8.pdf'),
    path.resolve(process.cwd(), 'dist', 'fasl9-physics8.pdf'),
  ];
  const pdfPath = candidates.find((p) => fs.existsSync(p));
  if (!pdfPath) {
    res.status(404).json({ error: 'فایل PDF کتابچه یافت نشد.' });
    return;
  }
  res.setHeader('Content-Type', 'application/pdf');
  res.setHeader(
    'Content-Disposition',
    `attachment; filename="fasl9-physics8.pdf"; filename*=UTF-8''${encodeURIComponent('فصل-نه-فیزیک-هشتم.pdf')}`
  );
  res.sendFile(pdfPath);
});

app.post('/api/analyze-document', upload.single('file'), async (req, res) => {
  let tempPath: string | undefined;
  let uploadedFileName: string | undefined;
  let ai: GoogleGenAI | undefined;

  try {
    const file = req.file;
    let buffer: Buffer | undefined;
    let fileName = 'document.pdf';
    let mimeType = 'application/pdf';

    if (file) {
      buffer = file.buffer;
      fileName = file.originalname || fileName;
      mimeType = resolveMimeType(fileName, file.mimetype);
    } else if (req.body && typeof req.body.dataBase64 === 'string') {
      fileName = String(req.body.fileName || fileName);
      mimeType = resolveMimeType(fileName, req.body.mimeType);
      buffer = Buffer.from(req.body.dataBase64, 'base64');
    }

    if (!buffer || buffer.length === 0) {
      res.status(400).json({ error: 'لطفاً یک فایل معتبر (PDF، Word، Excel یا PowerPoint) انتخاب کنید.' });
      return;
    }

    const customFocus =
      typeof req.body?.focus === 'string' && req.body.focus.trim()
        ? req.body.focus.trim()
        : 'استخراج متن از تصاویر، حذف موارد تکراری، خلاصه نکات کلیدی، فرمول‌ها و تمام نمونه سوالات';

    ai = getGeminiClient();
    const prepared = await prepareInputPart(ai, buffer, fileName, mimeType);
    tempPath = prepared.tempPath;
    uploadedFileName = prepared.uploadedFileName;

    const schema = {
      type: 'object',
      properties: {
        summary: { type: 'string', description: 'خلاصه جامع و منظم محتوای فایل به زبان فارسی' },
        keyPoints: {
          type: 'array',
          items: { type: 'string' },
          description: 'فهرست نکات کلیدی، تعاریف و مفاهیم مهم بدون تکرار',
        },
        formulas: {
          type: 'array',
          items: {
            type: 'object',
            properties: {
              expression: { type: 'string', description: 'فرمول ریاضی یا فیزیکی با نماد استاندارد لاتین' },
              description: { type: 'string', description: 'توضیح متغیرها و یکاها به فارسی' },
            },
            required: ['expression', 'description'],
          },
        },
        extractedQuestions: {
          type: 'array',
          items: {
            type: 'object',
            properties: {
              question: { type: 'string', description: 'متن کامل سوال استخراج‌شده' },
              type: { type: 'string', description: 'نوع سوال: تستی یا تشریحی یا جای‌خالی' },
              answerHint: { type: 'string', description: 'پاسخ کوتاه یا راهنمای حل در صورت وجود' },
            },
            required: ['question', 'type'],
          },
        },
        duplicatesNote: {
          type: 'string',
          description: 'یادداشت کوتاه درباره موارد تکراری شناسایی‌شده یا ساختار صفحات فایل',
        },
      },
      required: ['summary', 'keyPoints', 'formulas', 'extractedQuestions', 'duplicatesNote'],
    };

    const interaction = await ai.interactions.create({
      model: 'gemini-helium',
      system_instruction:
        'شما یک ویراستار و دبیر خبره فیزیک هشتم هستید. تمام متن‌ها، فرمول‌ها، جدول‌ها و نمونه سوالات موجود در فایل (حتی متن‌های درون عکس‌ها یا اسکن‌ها) را با دقت کامل استخراج کنید، موارد تکراری را حذف نمایید و خروجی را دقیقاً به زبان فارسی استاندارد و منظم در قالب JSON درخواستی برگردانید.',
      input: [
        prepared.part,
        {
          type: 'text',
          text: `این فایل آموزشی (${fileName}) را بررسی و تحلیل کن. تمرکز اصلی: ${customFocus}. هیچ نکته یا سوال جدیدی را از قلم نینداز و فرمول‌ها را دقیق و خوانا استخراج کن.`,
        },
      ],
      response_format: {
        type: 'text',
        mime_type: 'application/json',
        schema,
      },
      store: false,
    });

    const rawText = interaction.output_text?.trim() || '{}';
    let parsed: Record<string, unknown>;
    try {
      parsed = JSON.parse(rawText);
    } catch {
      parsed = {
        summary: rawText,
        keyPoints: [],
        formulas: [],
        extractedQuestions: [],
        duplicatesNote: 'پاسخ مدل به صورت متن خام دریافت شد.',
      };
    }

    res.json({
      fileName,
      mimeType,
      summary: String(parsed.summary || ''),
      keyPoints: Array.isArray(parsed.keyPoints) ? parsed.keyPoints : [],
      formulas: Array.isArray(parsed.formulas) ? parsed.formulas : [],
      extractedQuestions: Array.isArray(parsed.extractedQuestions) ? parsed.extractedQuestions : [],
      duplicatesNote: String(parsed.duplicatesNote || ''),
    });
  } catch (err: unknown) {
    const message = err instanceof Error ? err.message : 'خطای نامشخص در تحلیل فایل';
    console.error('Document analysis error:', message);
    res.status(500).json({
      error: `خطا در تحلیل فایل: ${message}`,
    });
  } finally {
    if (tempPath && fs.existsSync(tempPath)) {
      try {
        fs.unlinkSync(tempPath);
      } catch {
        // ignore cleanup error
      }
    }
    if (ai && uploadedFileName) {
      try {
        await ai.files.delete({ name: uploadedFileName });
      } catch {
        // ignore cleanup error
      }
    }
  }
});

app.post('/api/ask-document', upload.single('file'), async (req, res) => {
  let tempPath: string | undefined;
  let uploadedFileName: string | undefined;
  let ai: GoogleGenAI | undefined;

  try {
    const question = typeof req.body?.question === 'string' ? req.body.question.trim() : '';
    const analysisContext = typeof req.body?.context === 'string' ? req.body.context.trim() : '';

    if (!question) {
      res.status(400).json({ error: 'لطفاً سوال خود را وارد کنید.' });
      return;
    }

    ai = getGeminiClient();
    const inputParts: MediaOrTextPart[] = [];

    if (req.file && req.file.buffer.length > 0) {
      const fileName = req.file.originalname || 'document.pdf';
      const mimeType = resolveMimeType(fileName, req.file.mimetype);
      const prepared = await prepareInputPart(ai, req.file.buffer, fileName, mimeType);
      tempPath = prepared.tempPath;
      uploadedFileName = prepared.uploadedFileName;
      inputParts.push(prepared.part);
    }

    if (analysisContext) {
      inputParts.push({
        type: 'text',
        text: `خلاصه و متن استخراج‌شده قبلی از فایل:\n${analysisContext}`,
      });
    }

    inputParts.push({
      type: 'text',
      text: `سوال کاربر (فقط بر اساس محتوای فایل و جزوه پاسخ دقیق و علمی بده):\n${question}`,
    });

    const interaction = await ai.interactions.create({
      model: 'gemini-helium',
      system_instruction:
        'شما یک مدرس حرفه‌ای فیزیک هشتم هستید. پاسخ‌ها را کاملاً دقیق، شفاف، گام‌به‌گام و بر اساس محتوای سند ارائه‌شده به زبان فارسی بنویسید. اگر نکته‌ای در سند وجود نداشت، به وضوح ذکر کنید.',
      input: inputParts,
      store: false,
    });

    res.json({ answer: interaction.output_text?.trim() || 'پاسخی از مدل دریافت نشد.' });
  } catch (err: unknown) {
    const message = err instanceof Error ? err.message : 'خطای نامشخص در پاسخ به سوال';
    console.error('Ask document error:', message);
    res.status(500).json({ error: `خطا در پاسخ به سوال: ${message}` });
  } finally {
    if (tempPath && fs.existsSync(tempPath)) {
      try {
        fs.unlinkSync(tempPath);
      } catch {
        // ignore cleanup error
      }
    }
    if (ai && uploadedFileName) {
      try {
        await ai.files.delete({ name: uploadedFileName });
      } catch {
        // ignore cleanup error
      }
    }
  }
});

async function startServer() {
  if (!isProduction) {
    const { createServer: createViteServer } = await import('vite');
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  } else {
    const distDir = path.resolve(process.cwd(), 'dist');
    app.use(express.static(distDir));
    app.get('*', (_req, res) => {
      res.sendFile(path.join(distDir, 'index.html'));
    });
  }

  app.listen(PORT, '0.0.0.0', () => {
    console.log(`Server running on http://localhost:${PORT}`);
  });
}

startServer().catch((err) => {
  console.error('Failed to start server:', err);
  process.exit(1);
});
