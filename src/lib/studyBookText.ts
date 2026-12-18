import {
  BOOK_META,
  CORE_FORMULAS,
  DEDUPLICATION_SUMMARY,
  LESSON_SECTIONS,
} from '../data/physicsBookPart1';
import { DESCRIPTIVE_QUESTIONS } from '../data/physicsBookPart2';
import { MCQ_QUESTIONS } from '../data/physicsBookPart3';

export interface ExportSectionSelection {
  coverAndSummary: boolean;
  formulas: boolean;
  lessons: boolean;
  descriptive: boolean;
  mcq: boolean;
  answers: boolean;
}

export const DEFAULT_EXPORT_SELECTION: ExportSectionSelection = {
  coverAndSummary: true,
  formulas: true,
  lessons: true,
  descriptive: true,
  mcq: true,
  answers: true,
};

export interface DocBlock {
  text: string;
  heading?: 'TITLE' | 'SUBTITLE' | 'HEADING_1' | 'HEADING_2';
}

export function buildStudyBookBlocks(selection: ExportSectionSelection): DocBlock[] {
  const blocks: DocBlock[] = [];

  if (selection.coverAndSummary) {
    blocks.push({ text: BOOK_META.title, heading: 'TITLE' });
    blocks.push({ text: BOOK_META.subtitle, heading: 'SUBTITLE' });
    blocks.push({
      text: `${BOOK_META.grade} | ${BOOK_META.edition}\nمنبع تجمیع‌شده: ${BOOK_META.sourcePages} صفحه PDF اصلی (پس از حذف موارد تکراری و استخراج متن از تصاویر)\n`,
    });
    blocks.push({ text: 'گزارش تجمیع و حذف موارد تکراری', heading: 'HEADING_2' });
    for (const item of DEDUPLICATION_SUMMARY) {
      blocks.push({
        text: `• ${item.source} (${item.originalPages}): ${item.action}`,
      });
    }
    blocks.push({ text: '' });
  }

  if (selection.formulas) {
    blocks.push({ text: 'تقلب‌نامه طلایی: تمام فرمول‌های کلیدی فصل نه', heading: 'HEADING_1' });
    for (const f of CORE_FORMULAS) {
      const vars = f.variables.map((v) => `${v.symbol}: ${v.meaning}${v.unit ? ` (${v.unit})` : ''}`).join(' | ');
      blocks.push({
        text: `• ${f.title}\n  فرمول: ${f.expression}\n  متغیرها: ${vars}${f.tip ? `\n  نکته: ${f.tip}` : ''}`,
      });
    }
    blocks.push({ text: '' });
  }

  if (selection.lessons) {
    for (const ch of LESSON_SECTIONS) {
      blocks.push({ text: `${ch.number}: ${ch.title}`, heading: 'HEADING_1' });
      blocks.push({ text: `${ch.subtitle}\n${ch.summary}` });

      for (const block of ch.blocks) {
        if (block.type === 'heading') {
          blocks.push({ text: block.text, heading: 'HEADING_2' });
        } else if (block.type === 'paragraph') {
          blocks.push({ text: block.text });
        } else if (block.type === 'list') {
          if (block.title) blocks.push({ text: block.title, heading: 'HEADING_2' });
          blocks.push({ text: block.items.map((it) => `• ${it}`).join('\n') });
        } else if (block.type === 'callout') {
          blocks.push({ text: `[${block.title}]\n${block.body}` });
        } else if (block.type === 'table') {
          if (block.title) blocks.push({ text: block.title, heading: 'HEADING_2' });
          const headerLine = block.headers.join(' | ');
          const rowLines = block.rows.map((r) => r.join(' | '));
          blocks.push({ text: [headerLine, ...rowLines].join('\n') });
        } else if (block.type === 'worked_example') {
          blocks.push({
            text: `${block.label}\nصورت سوال: ${block.problem}\nراه‌حل:\n${block.solution.map((s) => `  - ${s}`).join('\n')}\nپاسخ نهایی: ${block.answer}${block.note ? `\n(${block.note})` : ''}`,
          });
        }
      }
      blocks.push({ text: '' });
    }
  }

  if (selection.descriptive) {
    blocks.push({ text: 'بانک جامع سوالات تشریحی و امتحانی', heading: 'HEADING_1' });
    const groups = Array.from(new Set(DESCRIPTIVE_QUESTIONS.map((q) => q.group)));
    for (const grp of groups) {
      blocks.push({ text: grp, heading: 'HEADING_2' });
      const items = DESCRIPTIVE_QUESTIONS.filter((q) => q.group === grp);
      for (const q of items) {
        let line = `${q.number}) [${q.topic}] ${q.text}`;
        if (q.subParts?.length) {
          line += '\n' + q.subParts.map((sp) => `   ${sp}`).join('\n');
        }
        if (selection.answers && q.answer) {
          line += `\n   پاسخ: ${q.answer}`;
        }
        blocks.push({ text: line });
      }
    }
    blocks.push({ text: '' });
  }

  if (selection.mcq) {
    blocks.push({ text: 'بانک جامع سوالات چهارگزینه‌ای (تستی)', heading: 'HEADING_1' });
    const banks = Array.from(new Set(MCQ_QUESTIONS.map((q) => q.bank)));
    for (const bank of banks) {
      blocks.push({ text: bank, heading: 'HEADING_2' });
      const items = MCQ_QUESTIONS.filter((q) => q.bank === bank);
      for (const q of items) {
        let line = `${q.number}) ${q.question}\n   ۱) ${q.options[0]}   ۲) ${q.options[1]}   ۳) ${q.options[2]}   ۴) ${q.options[3]}`;
        if (selection.answers && q.correctOption) {
          line += `\n   گزینه صحیح: ${q.correctOption}`;
          if (q.explanation) line += ` — ${q.explanation}`;
        }
        blocks.push({ text: line });
      }
    }
  }

  return blocks;
}

export function serializeStudyBookToText(selection: ExportSectionSelection): string {
  return buildStudyBookBlocks(selection)
    .map((b) => b.text)
    .join('\n\n');
}
