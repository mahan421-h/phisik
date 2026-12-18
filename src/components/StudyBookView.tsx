import React, { useMemo, useState } from 'react';
import { Eye, EyeOff, Search, CheckCircle2, XCircle, ChevronDown, ChevronUp } from 'lucide-react';
import { CORE_FORMULAS, LESSON_SECTIONS } from '../data/physicsBookPart1';
import { DESCRIPTIVE_QUESTIONS } from '../data/physicsBookPart2';
import { MCQ_QUESTIONS } from '../data/physicsBookPart3';
import type { LessonBlock, LessonSection } from '../types/studyBook';
import { PhysicsDiagram } from './SvgDiagrams';

function LessonBlockRenderer({ block }: { block: LessonBlock }) {
  switch (block.type) {
    case 'heading':
      return <h3 className="text-lg font-bold text-[#1E3A8A] pt-5 pb-1">{block.text}</h3>;

    case 'paragraph':
      return <p className="text-[15px] leading-[1.85] text-stone-700">{block.text}</p>;

    case 'list':
      return (
        <div className="space-y-2">
          {block.title && <h4 className="text-sm font-bold text-stone-900">{block.title}</h4>}
          <ul className="space-y-2 pr-5 list-disc marker:text-[#1E3A8A] text-[14.5px] leading-[1.8] text-stone-700">
            {block.items.map((item, i) => (
              <li key={i}>{item}</li>
            ))}
          </ul>
        </div>
      );

    case 'callout': {
      const toneClass =
        block.tone === 'warning'
          ? 'bg-amber-50/70 border-amber-200 text-amber-950'
          : block.tone === 'tip'
            ? 'bg-sky-50/70 border-sky-200 text-sky-950'
            : 'bg-stone-50 border-stone-200 text-stone-800';
      return (
        <div className={`p-4 sm:p-5 rounded-xl border ${toneClass} print-avoid-break`}>
          <div className="text-xs font-bold mb-1.5">{block.title}</div>
          <p className="text-sm leading-[1.8]">{block.body}</p>
        </div>
      );
    }

    case 'formulas':
      return (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3.5 print-avoid-break">
          {block.items.map((f) => (
            <div key={f.id} className="p-4 rounded-xl border border-stone-200 bg-[#FAFAF7] space-y-2.5">
              <div className="text-xs font-bold text-stone-800">{f.title}</div>
              <div className="math-expr text-center text-lg sm:text-xl font-semibold text-[#1E3A8A] bg-white border border-stone-200 rounded-lg py-2.5 px-3">
                {f.expression}
              </div>
              <div className="space-y-1 text-xs text-stone-600">
                {f.variables.map((v) => (
                  <div key={v.symbol} className="flex items-baseline justify-between gap-2">
                    <span>
                      <span className="math-expr font-semibold text-stone-900">{v.symbol}</span>: {v.meaning}
                    </span>
                    {v.unit && <span className="text-stone-400 shrink-0">{v.unit}</span>}
                  </div>
                ))}
              </div>
              {f.tip && <div className="text-xs text-[#B45309] pt-1 border-t border-stone-200/80">{f.tip}</div>}
            </div>
          ))}
        </div>
      );

    case 'table':
      return (
        <div className="space-y-2 print-avoid-break">
          {block.title && <h4 className="text-sm font-bold text-stone-900">{block.title}</h4>}
          <div className="overflow-x-auto rounded-xl border border-stone-200">
            <table className="w-full text-right text-xs sm:text-[13px] border-collapse">
              <thead className="bg-stone-100 text-stone-800">
                <tr>
                  {block.headers.map((h) => (
                    <th key={h} className="py-2.5 px-3 font-bold border-b border-stone-200 whitespace-nowrap">
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody className="divide-y divide-stone-100 bg-white text-stone-700">
                {block.rows.map((row, rIdx) => (
                  <tr key={rIdx} className="align-top">
                    {row.map((cell, cIdx) => (
                      <td
                        key={cIdx}
                        className={`py-2.5 px-3 leading-relaxed ${cIdx === 0 ? 'font-semibold text-stone-900' : ''}`}
                      >
                        {cell}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          {block.caption && <p className="text-xs text-stone-500">{block.caption}</p>}
        </div>
      );

    case 'diagram':
      return (
        <figure className="p-4 sm:p-5 rounded-xl border border-stone-200 bg-white space-y-3 print-avoid-break">
          <PhysicsDiagram diagramKey={block.diagramKey} />
          <figcaption className="text-xs text-stone-500 text-center">{block.caption}</figcaption>
        </figure>
      );

    case 'worked_example':
      return (
        <div className="p-4 sm:p-5 rounded-xl border border-stone-200 bg-white space-y-3 print-avoid-break">
          <div className="text-xs font-bold text-[#1E3A8A]">{block.label}</div>
          <p className="text-sm font-medium text-stone-900 leading-[1.8]">{block.problem}</p>
          <div className="space-y-1.5 pr-4 border-r border-stone-200 text-xs sm:text-[13px] text-stone-700 leading-[1.8]">
            {block.solution.map((step, i) => (
              <div key={i}>{step}</div>
            ))}
          </div>
          <div className="text-xs sm:text-sm font-bold text-emerald-800 bg-emerald-50/80 border border-emerald-200 rounded-lg px-3.5 py-2">
            پاسخ نهایی: {block.answer}
          </div>
          {block.note && <div className="text-xs text-stone-500">{block.note}</div>}
        </div>
      );
  }
}

export function LessonChapterCard({ chapter }: { chapter: LessonSection }) {
  return (
    <article
      id={chapter.id}
      className="print-page-break bg-white border border-stone-200 p-6 sm:p-9 space-y-5"
    >
      <header className="pb-5 border-b border-stone-200 space-y-2">
        <div className="flex flex-wrap items-center gap-2 text-xs text-stone-500">
          <span className="font-bold text-[#1E3A8A]">{chapter.number}</span>
          <span aria-hidden="true">·</span>
          <span>{chapter.sourceNote}</span>
        </div>
        <h2 className="text-2xl sm:text-3xl font-extrabold text-[#18181B] leading-tight">
          {chapter.title}
        </h2>
        <p className="text-sm text-stone-500">{chapter.subtitle}</p>
        <p className="text-sm text-stone-700 leading-[1.85] pt-1">{chapter.summary}</p>
      </header>

      <div className="space-y-4">
        {chapter.blocks.map((block, idx) => (
          <LessonBlockRenderer key={idx} block={block} />
        ))}
      </div>
    </article>
  );
}

export function FormulaCheatSheet() {
  return (
    <section className="print-page-break bg-white border border-stone-200 p-6 sm:p-9 space-y-6">
      <header className="pb-4 border-b border-stone-200">
        <div className="text-xs font-bold text-[#B45309] mb-1">ضمیمه الف · خلاصه سریع شب امتحان</div>
        <h2 className="text-2xl font-extrabold text-[#18181B]">تقلب‌نامه طلایی: تمام فرمول‌های فصل نه فیزیک هشتم</h2>
        <p className="text-sm text-stone-600 mt-1">
          تمام ۱۲ رابطهٔ کاربردی کتاب در یک نگاه — مناسب مرور سریع و چاپ جداگانه
        </p>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {CORE_FORMULAS.map((f, index) => (
          <div key={f.id} className="p-4 rounded-xl border border-stone-200 bg-[#FAFAF7] flex flex-col justify-between gap-3 print-avoid-break">
            <div className="space-y-2">
              <div className="flex items-baseline justify-between gap-2 text-xs">
                <span className="font-bold text-stone-900">{f.title}</span>
                <span className="text-stone-400 tabular-nums shrink-0">{index + 1}</span>
              </div>
              <div className="math-expr text-center text-base font-bold text-[#1E3A8A] bg-white border border-stone-200 rounded-lg py-2.5 px-2">
                {f.expression}
              </div>
            </div>
            <div className="space-y-1 text-[11.5px] text-stone-600">
              {f.variables.map((v) => (
                <div key={v.symbol}>
                  <span className="math-expr font-semibold text-stone-900">{v.symbol}</span>: {v.meaning}
                  {v.unit ? ` (${v.unit})` : ''}
                </div>
              ))}
            </div>
            {f.tip && <div className="text-[11px] text-[#B45309] pt-2 border-t border-stone-200/80">{f.tip}</div>}
          </div>
        ))}
      </div>
    </section>
  );
}

export function LessonsReaderView() {
  const [selectedChapter, setSelectedChapter] = useState<string>('all');

  const visibleChapters =
    selectedChapter === 'all'
      ? LESSON_SECTIONS
      : LESSON_SECTIONS.filter((c) => c.id === selectedChapter);

  return (
    <div className="space-y-6">
      {/* Chapter filter bar */}
      <div className="no-print flex flex-wrap items-center gap-1.5 p-1.5 bg-white border border-stone-200 rounded-xl overflow-x-auto">
        <button
          onClick={() => setSelectedChapter('all')}
          className={`px-3.5 py-2 text-xs font-semibold rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
            selectedChapter === 'all'
              ? 'bg-[#1E3A8A] text-white'
              : 'text-stone-600 hover:bg-stone-100 hover:text-stone-900'
          }`}
        >
          همه فصل‌ها و فرمول‌ها
        </button>
        <button
          onClick={() => setSelectedChapter('formulas')}
          className={`px-3.5 py-2 text-xs font-semibold rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
            selectedChapter === 'formulas'
              ? 'bg-[#B45309] text-white'
              : 'text-stone-600 hover:bg-stone-100 hover:text-stone-900'
          }`}
        >
          تقلب‌نامه فرمول‌ها
        </button>
        {LESSON_SECTIONS.map((ch) => (
          <button
            key={ch.id}
            onClick={() => setSelectedChapter(ch.id)}
            className={`px-3.5 py-2 text-xs font-semibold rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              selectedChapter === ch.id
                ? 'bg-[#1E3A8A] text-white'
                : 'text-stone-600 hover:bg-stone-100 hover:text-stone-900'
            }`}
          >
            {ch.number}
          </button>
        ))}
      </div>

      {selectedChapter === 'formulas' ? (
        <FormulaCheatSheet />
      ) : (
        <div className="space-y-6">
          {selectedChapter === 'all' && <FormulaCheatSheet />}
          {visibleChapters.map((ch) => (
            <LessonChapterCard key={ch.id} chapter={ch} />
          ))}
        </div>
      )}
    </div>
  );
}

export function DescriptiveBankSection({
  forceShowAnswers = false,
  compactMode = false,
}: {
  forceShowAnswers?: boolean;
  compactMode?: boolean;
}) {
  const groups = useMemo(
    () => Array.from(new Set(DESCRIPTIVE_QUESTIONS.map((q) => q.group))),
    []
  );
  const [selectedGroup, setSelectedGroup] = useState<string>('همه');
  const [search, setSearch] = useState('');
  const [showAllAnswers, setShowAllAnswers] = useState<boolean>(forceShowAnswers);
  const [openIds, setOpenIds] = useState<Record<string, boolean>>({});

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return DESCRIPTIVE_QUESTIONS.filter((item) => {
      if (!compactMode && selectedGroup !== 'همه' && item.group !== selectedGroup) return false;
      if (!compactMode && q) {
        const hay = `${item.text} ${item.topic} ${item.answer || ''} ${item.group}`.toLowerCase();
        return hay.includes(q);
      }
      return true;
    });
  }, [selectedGroup, search, compactMode]);

  const toggleOne = (id: string) => {
    setOpenIds((prev) => ({ ...prev, [id]: !prev[id] }));
  };

  return (
    <section className="space-y-5">
      {!compactMode && (
        <div className="no-print bg-white border border-stone-200 p-4 rounded-xl space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="relative flex-1 min-w-[220px]">
              <Search className="w-4 h-4 text-stone-400 absolute right-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="جستجو در سوالات تشریحی و پاسخ‌ها..."
                className="w-full pr-9 pl-3 py-2 text-sm border border-stone-200 rounded-lg bg-[#FAFAF7] focus:outline-none focus:border-[#1E3A8A]"
              />
            </div>

            <button
              onClick={() => setShowAllAnswers((s) => !s)}
              className="inline-flex items-center gap-2 px-4 py-2 text-xs font-semibold border border-stone-300 rounded-lg hover:bg-stone-50 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              {showAllAnswers ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
              <span>{showAllAnswers ? 'مخفی کردن پاسخ‌ها' : 'نمایش همه پاسخ‌ها'}</span>
            </button>
          </div>

          <div className="flex flex-wrap items-center gap-1.5">
            {['همه', ...groups].map((g) => (
              <button
                key={g}
                onClick={() => setSelectedGroup(g)}
                className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                  selectedGroup === g
                    ? 'bg-[#1E3A8A] text-white'
                    : 'bg-stone-100 text-stone-700 hover:bg-stone-200'
                }`}
              >
                {g}
              </button>
            ))}
          </div>
          <div className="text-xs text-stone-500 tabular-nums">
            نمایش {filtered.length} سوال از {DESCRIPTIVE_QUESTIONS.length} سوال تشریحی
          </div>
        </div>
      )}

      <div className="bg-white border border-stone-200 p-5 sm:p-8 space-y-5">
        <header className="pb-4 border-b border-stone-200">
          <div className="text-xs font-bold text-[#B45309] mb-1">ضمیمه ب · سوالات تشریحی و حل مسائل</div>
          <h2 className="text-2xl font-extrabold text-[#18181B]">بانک جامع سوالات تشریحی و امتحانی</h2>
          <p className="text-xs text-stone-500 mt-1">
            شامل آزمون دبیرستان کاویان، مسائل مدارها، جریان و بار، ۱۰ سوال مهم الکتروسکوپ، ۹۰ سوال ۲۰شو، تمرین‌های کتاب و کاربرگ‌های جای‌خالی
          </p>
        </header>

        <div className="divide-y divide-stone-200">
          {filtered.map((q) => {
            const isOpen = forceShowAnswers || showAllAnswers || !!openIds[q.id];
            return (
              <div key={q.id} className="py-4 space-y-2.5 print-avoid-break">
                <div className="flex flex-wrap items-center gap-2 text-xs text-stone-500">
                  <span className="font-bold text-[#1E3A8A] tabular-nums">سوال {q.number}</span>
                  <span aria-hidden="true">·</span>
                  <span>{q.group}</span>
                  <span aria-hidden="true">·</span>
                  <span>{q.topic}</span>
                  {q.difficulty && (
                    <>
                      <span aria-hidden="true">·</span>
                      <span className={q.difficulty === 'تیزهوشان' ? 'text-[#B45309] font-semibold' : ''}>
                        {q.difficulty}
                      </span>
                    </>
                  )}
                </div>

                <p className="text-sm sm:text-[15px] font-medium text-stone-900 leading-[1.85] whitespace-pre-line">
                  {q.text}
                </p>

                {q.subParts && (
                  <div className="space-y-1 pr-4 text-sm text-stone-700">
                    {q.subParts.map((sp, i) => (
                      <div key={i}>{sp}</div>
                    ))}
                  </div>
                )}

                {q.answer && (
                  <>
                    {!compactMode && !showAllAnswers && !forceShowAnswers && (
                      <button
                        onClick={() => toggleOne(q.id)}
                        className="no-print inline-flex items-center gap-1 text-xs font-semibold text-[#1E3A8A] hover:underline cursor-pointer"
                      >
                        {isOpen ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                        <span>{isOpen ? 'بستن پاسخ' : 'مشاهده پاسخ تشریحی'}</span>
                      </button>
                    )}

                    <div
                      className={`${
                        isOpen ? 'block' : 'hidden answer-hidden-screen'
                      } text-xs sm:text-[13.5px] leading-[1.85] text-stone-800 bg-[#F8F6F1] border border-stone-200 rounded-lg p-3.5 whitespace-pre-line`}
                    >
                      <span className="font-bold text-[#0F766E] ml-1">پاسخ:</span>
                      {q.answer}
                    </div>
                  </>
                )}
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}

export function McqBankSection({
  forceShowAnswers = false,
  compactMode = false,
}: {
  forceShowAnswers?: boolean;
  compactMode?: boolean;
}) {
  const banks = useMemo(() => Array.from(new Set(MCQ_QUESTIONS.map((q) => q.bank))), []);
  const [selectedBank, setSelectedBank] = useState<string>('همه');
  const [search, setSearch] = useState('');
  const [showAllAnswers, setShowAllAnswers] = useState<boolean>(forceShowAnswers);
  const [picked, setPicked] = useState<Record<string, number>>({});

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return MCQ_QUESTIONS.filter((item) => {
      if (!compactMode && selectedBank !== 'همه' && item.bank !== selectedBank) return false;
      if (!compactMode && q) {
        const hay = `${item.question} ${item.topic} ${item.options.join(' ')} ${item.explanation || ''}`.toLowerCase();
        return hay.includes(q);
      }
      return true;
    });
  }, [selectedBank, search, compactMode]);

  const answeredCount = Object.keys(picked).length;
  const correctCount = Object.entries(picked).filter(([id, opt]) => {
    const found = MCQ_QUESTIONS.find((m) => m.id === id);
    return found?.correctOption === opt;
  }).length;

  return (
    <section className="space-y-5">
      {!compactMode && (
        <div className="no-print bg-white border border-stone-200 p-4 rounded-xl space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="relative flex-1 min-w-[220px]">
              <Search className="w-4 h-4 text-stone-400 absolute right-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="جستجو در تست‌ها و پاسخنامه..."
                className="w-full pr-9 pl-3 py-2 text-sm border border-stone-200 rounded-lg bg-[#FAFAF7] focus:outline-none focus:border-[#1E3A8A]"
              />
            </div>

            <button
              onClick={() => setShowAllAnswers((s) => !s)}
              className="inline-flex items-center gap-2 px-4 py-2 text-xs font-semibold border border-stone-300 rounded-lg hover:bg-stone-50 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              {showAllAnswers ? <EyeOff className="w-3.5 h-3.5" /> : <Eye className="w-3.5 h-3.5" />}
              <span>{showAllAnswers ? 'مخفی کردن پاسخنامه' : 'نمایش پاسخنامه تشریحی'}</span>
            </button>
          </div>

          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex flex-wrap items-center gap-1.5">
              {['همه', ...banks].map((b) => (
                <button
                  key={b}
                  onClick={() => setSelectedBank(b)}
                  className={`px-3 py-1.5 text-xs font-medium rounded-md transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
                    selectedBank === b
                      ? 'bg-[#1E3A8A] text-white'
                      : 'bg-stone-100 text-stone-700 hover:bg-stone-200'
                  }`}
                >
                  {b}
                </button>
              ))}
            </div>

            <div className="text-xs text-stone-500 tabular-nums">
              {filtered.length} تست
              {answeredCount > 0 && ` · پاسخ‌های درست شما: ${correctCount} از ${answeredCount}`}
            </div>
          </div>
        </div>
      )}

      <div className="bg-white border border-stone-200 p-5 sm:p-8 space-y-5">
        <header className="pb-4 border-b border-stone-200">
          <div className="text-xs font-bold text-[#B45309] mb-1">ضمیمه پ · تست‌زنی و پاسخنامه تشریحی</div>
          <h2 className="text-2xl font-extrabold text-[#18181B]">بانک جامع سوالات چهارگزینه‌ای</h2>
          <p className="text-xs text-stone-500 mt-1">
            شامل کل ۹۰ تست اصلی با کلید و پاسخ تشریحی، تست‌های برگزیده تیزهوشان و خیلی سبز، و تست‌های تکمیلی الکتریسیته ساکن و جریان
          </p>
        </header>

        <div className="divide-y divide-stone-200">
          {filtered.map((q) => {
            const userChoice = picked[q.id];
            const reveal = forceShowAnswers || showAllAnswers || userChoice !== undefined;
            return (
              <div key={q.id} className="py-4 space-y-3 print-avoid-break">
                <div className="flex flex-wrap items-center gap-2 text-xs text-stone-500">
                  <span className="font-bold text-[#1E3A8A] tabular-nums">تست {q.number}</span>
                  <span aria-hidden="true">·</span>
                  <span>{q.bank}</span>
                  <span aria-hidden="true">·</span>
                  <span>{q.topic}</span>
                </div>

                <p className="text-sm sm:text-[15px] font-medium text-stone-900 leading-[1.85]">
                  {q.question}
                </p>

                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                  {q.options.map((opt, idx) => {
                    const optNum = (idx + 1) as 1 | 2 | 3 | 4;
                    const isSelected = userChoice === optNum;
                    const isCorrect = q.correctOption === optNum;
                    let cls =
                      'border-stone-200 bg-[#FAFAF7] text-stone-800 hover:bg-stone-100';
                    if (reveal && isCorrect) {
                      cls = 'border-emerald-300 bg-emerald-50 text-emerald-950 font-semibold';
                    } else if (isSelected && !isCorrect) {
                      cls = 'border-rose-300 bg-rose-50 text-rose-950';
                    }
                    return (
                      <button
                        key={optNum}
                        type="button"
                        disabled={compactMode}
                        onClick={() => setPicked((p) => ({ ...p, [q.id]: optNum }))}
                        className={`text-right px-3 py-2 rounded-lg border text-xs sm:text-[13px] leading-relaxed flex items-start justify-between gap-2 transition-colors ${
                          compactMode ? 'cursor-default' : 'cursor-pointer'
                        } ${cls}`}
                      >
                        <span>
                          <span className="font-bold ml-1.5 tabular-nums">{optNum})</span>
                          {opt}
                        </span>
                        {reveal && isCorrect && (
                          <CheckCircle2 className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                        )}
                        {isSelected && !isCorrect && (
                          <XCircle className="w-4 h-4 text-rose-600 shrink-0 mt-0.5" />
                        )}
                      </button>
                    );
                  })}
                </div>

                {q.explanation && (
                  <div
                    className={`${
                      reveal ? 'block' : 'hidden answer-hidden-screen'
                    } text-xs sm:text-[13px] text-stone-700 bg-stone-50 border border-stone-200 rounded-lg px-3.5 py-2.5 leading-[1.8]`}
                  >
                    <span className="font-bold text-[#1E3A8A] ml-1">پاسخ تشریحی (گزینه {q.correctOption}):</span>
                    {q.explanation}
                  </div>
                )}
              </div>
            );
          })}
        </div>

        {/* Printable compact answer key table for classic 90 MCQs */}
        <div className="pt-6 border-t border-stone-300 print-avoid-break">
          <h3 className="text-base font-bold text-[#18181B] mb-3">پاسخنامه کلیدی سریع — بانک ۹۰ تستی</h3>
          <div className="grid grid-cols-5 sm:grid-cols-9 md:grid-cols-10 gap-1.5 text-center text-xs tabular-nums">
            {MCQ_QUESTIONS.filter((m) => m.bank === 'بانک جامع ۹۰ تستی').map((m) => (
              <div key={m.id} className="border border-stone-200 rounded py-1 px-1 bg-[#FAFAF7]">
                <span className="text-stone-500">{m.number}:</span>{' '}
                <span className="font-bold text-[#1E3A8A]">{m.correctOption}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}

export function QuestionsBankView() {
  const [tab, setTab] = useState<'descriptive' | 'mcq'>('descriptive');

  return (
    <div className="space-y-5">
      <div className="no-print inline-flex items-center gap-1 p-1 bg-white border border-stone-200 rounded-xl">
        <button
          onClick={() => setTab('descriptive')}
          className={`px-4 py-2 text-xs font-semibold rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
            tab === 'descriptive'
              ? 'bg-[#1E3A8A] text-white'
              : 'text-stone-600 hover:bg-stone-100 hover:text-stone-900'
          }`}
        >
          سوالات تشریحی و امتحانی ({DESCRIPTIVE_QUESTIONS.length})
        </button>
        <button
          onClick={() => setTab('mcq')}
          className={`px-4 py-2 text-xs font-semibold rounded-lg transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
            tab === 'mcq'
              ? 'bg-[#1E3A8A] text-white'
              : 'text-stone-600 hover:bg-stone-100 hover:text-stone-900'
          }`}
        >
          تست‌ها و پاسخنامه تشریحی ({MCQ_QUESTIONS.length})
        </button>
      </div>

      {tab === 'descriptive' ? <DescriptiveBankSection /> : <McqBankSection />}
    </div>
  );
}
