import React from 'react';
import { BookOpen, Printer, FileText } from 'lucide-react';
import { BOOK_META, DEDUPLICATION_SUMMARY, LESSON_SECTIONS } from '../data/physicsBookPart1';
import { DESCRIPTIVE_QUESTIONS } from '../data/physicsBookPart2';
import { MCQ_QUESTIONS } from '../data/physicsBookPart3';
import { CoverPhysicsArt } from './SvgDiagrams';

interface BookCoverProps {
  onOpenReader: () => void;
  onExportPdf: () => void;
  onOpenDocs: () => void;
}

export function BookCover({ onOpenReader, onExportPdf, onOpenDocs }: BookCoverProps) {
  const totalDescriptive = DESCRIPTIVE_QUESTIONS.length;
  const totalMcq = MCQ_QUESTIONS.length;

  return (
    <div className="space-y-10">
      {/* Official Printable A4 Book Cover */}
      <section
        className="print-book-cover relative bg-white border border-stone-300 shadow-[0_12px_40px_-16px_rgba(28,25,23,0.14)] overflow-hidden mx-auto max-w-[820px]"
        aria-label="جلد کتاب فصل نه فیزیک هشتم"
      >
        {/* Top architectural lapis bar */}
        <div className="h-3 w-full bg-[#1E3A8A]" />

        <div className="p-8 sm:p-12 md:p-14 flex flex-col justify-between min-h-[680px]">
          {/* Header edition line */}
          <div className="flex flex-wrap items-center justify-between gap-2 pb-5 border-b border-stone-200 text-xs text-stone-500">
            <span className="font-semibold text-[#1E3A8A]">{BOOK_META.grade}</span>
            <span>{BOOK_META.edition}</span>
          </div>

          {/* Center title & physics artwork */}
          <div className="my-10 text-center space-y-6">
            <div className="text-sm font-medium text-[#B45309] tracking-normal">
              درسنامه · فرمول‌ها · بانک سوالات تشریحی و تستی با پاسخنامه کامل
            </div>

            <h1 className="text-4xl sm:text-5xl md:text-6xl font-black text-[#18181B] leading-[1.2] text-balance">
              {BOOK_META.title}
            </h1>

            <p className="font-serif text-lg sm:text-xl text-stone-600 max-w-xl mx-auto leading-relaxed">
              {BOOK_META.subtitle}
            </p>

            <div className="py-5">
              <CoverPhysicsArt />
            </div>

            {/* Clean unboxed cover stats */}
            <div className="flex flex-wrap items-center justify-center gap-x-5 gap-y-2 pt-3 text-sm text-stone-600 tabular-nums">
              <span>{LESSON_SECTIONS.length} فصل درسنامه کامل</span>
              <span className="text-stone-300" aria-hidden="true">·</span>
              <span>{totalDescriptive} سوال تشریحی و امتحانی</span>
              <span className="text-stone-300" aria-hidden="true">·</span>
              <span>{totalMcq} تست با پاسخنامه تشریحی</span>
              <span className="text-stone-300" aria-hidden="true">·</span>
              <span>۱۲ فرمول کلیدی</span>
            </div>
          </div>

          {/* Bottom cover colophon */}
          <div className="pt-5 border-t border-stone-200 flex flex-wrap items-center justify-between gap-3 text-xs text-stone-500">
            <span>الکتریسیته ساکن · الکتریسیته جاری · قانون اهم · مدارها · باتری‌ها</span>
            <span className="tabular-nums">استخراج و پالایش از {BOOK_META.sourcePages} صفحه منبع اصلی</span>
          </div>
        </div>

        {/* Bottom thin bronze accent bar */}
        <div className="h-1.5 w-full bg-[#B45309]" />
      </section>

      {/* Screen-only Action Bar below cover */}
      <div className="no-print max-w-[820px] mx-auto flex flex-wrap items-center justify-center gap-3">
        <button
          onClick={onExportPdf}
          className="inline-flex items-center gap-2 px-6 py-3 bg-[#1E3A8A] text-white text-sm font-semibold rounded-lg hover:bg-[#1e3170] transition-colors whitespace-nowrap shrink-0 cursor-pointer"
        >
          <Printer className="w-4 h-4" />
          <span>چاپ و دانلود PDF کامل (با جلد)</span>
        </button>

        <button
          onClick={onOpenReader}
          className="inline-flex items-center gap-2 px-5 py-3 bg-white border border-stone-300 text-stone-800 text-sm font-semibold rounded-lg hover:bg-stone-50 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
        >
          <BookOpen className="w-4 h-4" />
          <span>مطالعه درسنامه و سوالات</span>
        </button>

        <button
          onClick={onOpenDocs}
          className="inline-flex items-center gap-2 px-5 py-3 bg-white border border-stone-300 text-stone-800 text-sm font-semibold rounded-lg hover:bg-stone-50 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
        >
          <FileText className="w-4 h-4" />
          <span>ذخیره در Google Docs</span>
        </button>
      </div>

      {/* Printable Table of Contents & Deduplication Report (Page 2 in PDF) */}
      <section className="print-page-break max-w-[820px] mx-auto bg-white border border-stone-200 p-7 sm:p-10 space-y-8">
        <div>
          <h2 className="text-2xl font-bold text-[#18181B]">فهرست مطالب کتاب</h2>
          <p className="text-sm text-stone-600 mt-1.5 leading-relaxed">{BOOK_META.totalSummaryText}</p>
        </div>

        <div className="divide-y divide-stone-200 border-y border-stone-200">
          {LESSON_SECTIONS.map((ch) => (
            <div key={ch.id} className="py-3 flex items-baseline justify-between gap-4">
              <div className="min-w-0">
                <span className="text-xs font-semibold text-[#1E3A8A] ml-2">{ch.number}</span>
                <span className="text-sm font-bold text-stone-900">{ch.title}</span>
                <div className="text-xs text-stone-500 mt-0.5">{ch.subtitle}</div>
              </div>
              <span className="text-xs text-stone-400 shrink-0 tabular-nums">درسنامه</span>
            </div>
          ))}
          <div className="py-3 flex items-baseline justify-between gap-4">
            <div>
              <span className="text-xs font-semibold text-[#B45309] ml-2">ضمیمه الف</span>
              <span className="text-sm font-bold text-stone-900">تقلب‌نامه طلایی فرمول‌ها و ۱۱ نماد الکترونیکی</span>
            </div>
            <span className="text-xs text-stone-400 shrink-0 tabular-nums">۱۲ فرمول</span>
          </div>
          <div className="py-3 flex items-baseline justify-between gap-4">
            <div>
              <span className="text-xs font-semibold text-[#B45309] ml-2">ضمیمه ب</span>
              <span className="text-sm font-bold text-stone-900">بانک سوالات تشریحی (کاویان، مدارها، الکتروسکوپ، ۲۰شو، کتاب)</span>
            </div>
            <span className="text-xs text-stone-400 shrink-0 tabular-nums">{totalDescriptive} سوال</span>
          </div>
          <div className="py-3 flex items-baseline justify-between gap-4">
            <div>
              <span className="text-xs font-semibold text-[#B45309] ml-2">ضمیمه پ</span>
              <span className="text-sm font-bold text-stone-900">بانک جامع تستی (۹۰ تستی + تیزهوشان خیلی سبز + تکمیلی)</span>
            </div>
            <span className="text-xs text-stone-400 shrink-0 tabular-nums">{totalMcq} تست</span>
          </div>
        </div>

        {/* Deduplication report */}
        <div className="space-y-3">
          <h3 className="text-base font-bold text-[#18181B]">گزارش دقیق پالایش و حذف موارد تکراری از ۱۹۰ صفحه اصلی</h3>
          <div className="overflow-x-auto">
            <table className="w-full text-right text-xs border-collapse">
              <thead>
                <tr className="border-b border-stone-300 text-stone-600">
                  <th className="py-2 pl-3 font-semibold">بخش / منبع</th>
                  <th className="py-2 px-3 font-semibold">صفحات اصلی در PDF</th>
                  <th className="py-2 pr-3 font-semibold">اقدام انجام‌شده</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-stone-100 text-stone-700">
                {DEDUPLICATION_SUMMARY.map((row) => (
                  <tr key={row.source}>
                    <td className="py-2.5 pl-3 font-medium text-stone-900">{row.source}</td>
                    <td className="py-2.5 px-3 text-stone-500 tabular-nums">{row.originalPages}</td>
                    <td className="py-2.5 pr-3">{row.action}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>
    </div>
  );
}
