import React, { useState } from 'react';
import { Download, ExternalLink, FileText, BookOpen, Layers, CheckCircle2 } from 'lucide-react';
import pdfMeta from '../data/generatedPdfMeta.json';

const TO_FA = (val: string | number) =>
  String(val).replace(/\d/g, (d) => '۰۱۲۳۴۵۶۷۸۹'[Number(d)]);

const SECTION_CARDS = [
  {
    title: 'جلد اختصاصی و فهرست مطالب',
    range: 'ص ۱ تا ۲',
    detail: 'جلد «فصل نه فیزیک هشتم»، فهرست دقیق تمام صفحات و گزارش راستی‌آزمایی کلیدها و حذف ۳۲ صفحه تکراری، تبلیغاتی و سفید.',
  },
  {
    title: 'بخش ۱ · درسنامه جامع استاد',
    range: 'ص ۳ تا ۴۳',
    detail: '۴۰ برگ اصلی استاد به صورت تمام‌صفحه A4 بدون کوچک‌سازی: الکتریسیته ساکن، الکتروسکوپ، جریان، قانون اهم، مدارها و باتری‌ها.',
  },
  {
    title: 'بخش ۲ · فرمول‌ها، نکات عکس‌ها و اینفوگرافیک‌ها',
    range: 'ص ۴۴ تا ۶۶',
    detail: 'تقلب‌نامه ۱۲ فرمول و جدول تریبوالکتریک، متن استخراج‌شده از اسکرین‌شات‌های تلگرام (۴۴۴۲، ۴۲۴۱ و پاسخ‌های معلم) + ۱۶ اینفوگرافیک تمام‌صفحه.',
  },
  {
    title: 'بخش ۳ · تشریحی (سوال ← پاسخ) و ۲۰شو',
    range: 'ص ۶۷ تا ۱۱۹',
    detail: '۱۴۵ سوال تشریحی تایپ‌شده با پاسخ تاییدشده بلافاصله زیر هر سوال، به‌همراه تمام برگ‌های اصلی مدارها، آزمون کاویان، ۲۰شو و کتاب تمام‌صفحه.',
  },
  {
    title: 'بخش ۴ · بانک تست (تست ← پاسخ) و تصاویر',
    range: 'ص ۱۲۰ تا ۲۰۳',
    detail: '۱۲۴ تست تایپ‌شده با کلید تاییدشده (تطبیق ۹۰ از ۹۰ با ص ۴۲) و توضیح زیر هر تست + تمام تست‌های تصویری بزرگ و برگ‌های اصلی تمام‌صفحه.',
  },
  {
    title: 'بخش ۵ · کلیدها و پاسخنامه‌های اصلی معلم',
    range: 'ص ۲۰۴ تا ۲۲۱',
    detail: 'کلید چاپی و پاسخنامه تشریحی بانک ۹۰ تستی، کلیدهای دست‌نویس ص ۶۴ و ۶۷ با رونویسی خوانا، پاسخنامه چاپی و تیزهوشان تمام‌صفحه.',
  },
];

export function RealPdfViewer() {
  const [activePage, setActivePage] = useState<number>(1);
  const [viewerKey, setViewerKey] = useState<number>(0);

  const pdfSrc = `${pdfMeta.pdfUrl}#page=${activePage}&view=FitH`;

  const handleJump = (page: number) => {
    setActivePage(page);
    setViewerKey((k) => k + 1);
  };

  return (
    <div className="space-y-5">
      {/* Compact Editorial Download Header */}
      <section className="bg-white border border-stone-200 rounded-xl p-5 sm:p-6 space-y-4">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <div className="space-y-1.5">
            <div className="flex items-center gap-2 text-xs font-bold text-[#1E3A8A]">
              <FileText className="w-4 h-4" />
              <span>فایل واقعی PDF · آماده چاپ مستقیم A4 (بدون قالب HTML)</span>
            </div>
            <h1 className="text-xl sm:text-2xl font-extrabold text-[#18181B]">
              کتابچه کامل فصل نه فیزیک هشتم
            </h1>
            <p className="text-xs sm:text-sm text-stone-600 leading-relaxed">
              {TO_FA(pdfMeta.totalPages)} صفحه مرتب‌شده از {TO_FA(pdfMeta.sourcePages)} صفحه مرجع —{' '}
              {TO_FA(pdfMeta.keptUniqueSourcePages)} برگ اصلی حفظ شده (همراه تمام شکل‌ها و عکس تست‌ها) و{' '}
              {TO_FA(pdfMeta.removedDuplicatePages)} صفحه تکراری، تبلیغاتی و سفید حذف شده است ({TO_FA(pdfMeta.fileSizeMB)} مگابایت).
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2.5 shrink-0">
            <a
              href="/api/download-pdf"
              download={pdfMeta.downloadName}
              className="inline-flex items-center justify-center gap-2 px-5 py-2.5 text-sm font-bold text-white bg-[#1E3A8A] rounded-lg hover:bg-[#162d6b] transition-colors whitespace-nowrap"
            >
              <Download className="w-4 h-4" />
              <span>دانلود مستقیم PDF</span>
            </a>

            <a
              href={pdfMeta.pdfUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center justify-center gap-1.5 px-4 py-2.5 text-xs font-semibold text-stone-800 border border-stone-300 bg-[#FAFAF7] rounded-lg hover:bg-stone-100 transition-colors whitespace-nowrap"
            >
              <ExternalLink className="w-3.5 h-3.5" />
              <span>باز کردن فایل اصلی</span>
            </a>
          </div>
        </div>

        {/* Real PDF Page Jump Navigation */}
        <div className="pt-3 border-t border-stone-200 flex flex-wrap items-center gap-1.5">
          <span className="text-xs font-semibold text-stone-500 ml-2">پرش مستقیم به بخش در PDF:</span>
          {pdfMeta.sectionJumps.map((j) => {
            const active = activePage === j.page;
            return (
              <button
                key={`${j.label}_${j.page}`}
                type="button"
                onClick={() => handleJump(j.page)}
                className={`px-3 py-1.5 text-xs font-semibold rounded-md transition-colors whitespace-nowrap cursor-pointer ${
                  active
                    ? 'bg-[#1E3A8A] text-white'
                    : 'bg-stone-100 text-stone-700 hover:bg-stone-200'
                }`}
              >
                {j.label} <span className={active ? 'text-blue-200' : 'text-stone-400'}>(ص {TO_FA(j.page)})</span>
              </button>
            );
          })}
        </div>
      </section>

      {/* Embedded Native PDF Viewer */}
      <section className="bg-stone-800 border border-stone-300 rounded-xl overflow-hidden shadow-sm">
        <div className="bg-stone-900 text-stone-200 px-4 py-2 flex items-center justify-between text-xs">
          <div className="flex items-center gap-2">
            <BookOpen className="w-3.5 h-3.5 text-[#FCD34D]" />
            <span>پیش‌نمایش فایل PDF واقعی — صفحه {TO_FA(activePage)} از {TO_FA(pdfMeta.totalPages)}</span>
          </div>
          <a
            href="/api/download-pdf"
            download={pdfMeta.downloadName}
            className="text-[#FCD34D] hover:underline font-semibold"
          >
            دریافت فایل ({TO_FA(pdfMeta.fileSizeMB)} MB)
          </a>
        </div>

        <iframe
          key={viewerKey}
          src={pdfSrc}
          title="کتابچه PDF فصل نه فیزیک هشتم"
          className="w-full h-[78vh] min-h-[620px] bg-stone-200 border-0"
        />

        <div className="bg-[#F8F6F1] border-t border-stone-200 px-4 py-3 text-xs text-stone-600 flex flex-wrap items-center justify-between gap-2">
          <span>
            اگر مرورگر شما پیش‌نمایش PDF را داخل صفحه نمایش نداد، روی «دانلود مستقیم PDF» یا «باز کردن فایل اصلی» بزنید تا فایل اصلی چاپی باز شود.
          </span>
          <a
            href="/api/download-pdf"
            download={pdfMeta.downloadName}
            className="font-bold text-[#1E3A8A] hover:underline whitespace-nowrap"
          >
            دانلود مستقیم فایل PDF ←
          </a>
        </div>
      </section>

      {/* Concise Structure Breakdown */}
      <section className="bg-white border border-stone-200 rounded-xl p-5 sm:p-6 space-y-4">
        <div className="flex items-center gap-2 text-sm font-bold text-[#0F2557]">
          <Layers className="w-4 h-4 text-[#B45309]" />
          <span>ساختار دقیق صفحات داخل فایل PDF</span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          {SECTION_CARDS.map((card) => (
            <div key={card.title} className="p-4 rounded-lg border border-stone-200 bg-[#FAFAF7] space-y-1.5">
              <div className="flex items-start justify-between gap-2">
                <h2 className="text-xs sm:text-sm font-bold text-stone-900">{card.title}</h2>
                <span className="text-[11px] font-bold text-[#1E3A8A] shrink-0">{card.range}</span>
              </div>
              <p className="text-xs text-stone-600 leading-relaxed">{card.detail}</p>
            </div>
          ))}
        </div>

        <div className="pt-2 flex items-start gap-2 text-xs text-emerald-900 bg-emerald-50 border border-emerald-200 rounded-lg px-3.5 py-2.5">
          <CheckCircle2 className="w-4 h-4 text-emerald-700 shrink-0 mt-0.5" />
          <span>
            این فایل به‌صورت واقعی و با قالب استاندارد A4 تولید شده و تمام تست‌های تصویری و عکس‌های جزوه استاد عیناً در آن حفظ شده‌اند. برای چاپ دو‌رو یا تک‌رو، کافی است فایل دانلودشده را مستقیماً پرینت بگیرید.
          </span>
        </div>
      </section>
    </div>
  );
}
