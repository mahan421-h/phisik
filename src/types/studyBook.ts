export type Difficulty = 'پایه' | 'استاندارد' | 'تیزهوشان';

export interface FormulaItem {
  id: string;
  title: string;
  expression: string;
  variables: { symbol: string; meaning: string; unit?: string }[];
  tip?: string;
}

export interface ComparisonRow {
  feature: string;
  values: string[];
}

export interface LessonSection {
  id: string;
  number: string;
  title: string;
  subtitle: string;
  sourceNote: string;
  summary: string;
  blocks: LessonBlock[];
}

export type LessonBlock =
  | { type: 'heading'; text: string }
  | { type: 'paragraph'; text: string }
  | { type: 'list'; title?: string; items: string[] }
  | { type: 'callout'; title: string; body: string; tone?: 'info' | 'warning' | 'tip' }
  | { type: 'formulas'; items: FormulaItem[] }
  | {
      type: 'table';
      title?: string;
      headers: string[];
      rows: string[][];
      caption?: string;
    }
  | {
      type: 'diagram';
      diagramKey:
        | 'ohm_triangle'
        | 'ammeter_voltmeter'
        | 'wire_resistance'
        | 'series_parallel'
        | 'electroscope_states'
        | 'electronic_symbols'
        | 'battery_symbols'
        | 'current_direction';
      caption: string;
    }
  | {
      type: 'worked_example';
      label: string;
      problem: string;
      solution: string[];
      answer: string;
      note?: string;
    };

export interface DescriptiveQuestion {
  id: string;
  number: number;
  group:
    | 'آزمون کاویان'
    | 'مسائل مدارها'
    | 'مسائل جریان و بار'
    | 'الکتروسکوپ مهم امتحانی'
    | 'تشریحی ۲۰شو'
    | 'تمرین‌های کتاب'
    | 'جای‌خالی و صحیح‌غلط';
  topic: string;
  text: string;
  subParts?: string[];
  answer?: string;
  sourceRef?: string;
  difficulty?: Difficulty;
}

export interface McqQuestion {
  id: string;
  number: number;
  bank: 'بانک جامع ۹۰ تستی' | 'تیزهوشان و خیلی سبز' | 'تست‌های تکمیلی الکتریسیته ساکن';
  topic: string;
  question: string;
  options: [string, string, string, string];
  correctOption?: 1 | 2 | 3 | 4;
  explanation?: string;
  sourceRef?: string;
  difficulty?: Difficulty;
}

export interface TriboelectricEntry {
  rank: number;
  material: string;
  tendency: string;
}

export interface AnalyzedDocumentResult {
  fileName: string;
  mimeType: string;
  summary: string;
  keyPoints: string[];
  formulas: { expression: string; description: string }[];
  extractedQuestions: { question: string; type: string; answerHint?: string }[];
  duplicatesNote: string;
}
