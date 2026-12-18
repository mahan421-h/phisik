import React, { useState } from 'react';
import { Download } from 'lucide-react';
import { RealPdfViewer } from './components/RealPdfViewer';
import {
  LessonsReaderView,
  QuestionsBankView,
} from './components/StudyBookView';
import { DocumentAnalyzer } from './components/DocumentAnalyzer';
import { GoogleDocsExport } from './components/GoogleDocsExport';
import { BOOK_META } from './data/physicsBookPart1';
import pdfMeta from './data/generatedPdfMeta.json';

type AppTab = 'pdf' | 'lessons' | 'questions' | 'tools';

export default function App() {
  const [activeTab, setActiveTab] = useState<AppTab>('pdf');
  const [pendingAppend, setPendingAppend] = useState<{ title: string; content: string } | null>(null);

  const handleSendToDocs = (title: string, content: string) => {
    setPendingAppend({ title, content });
    setActiveTab('tools');
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#F8F6F1] text-[#1C1917]">
      {/* Strict 3-zone single-row Top Bar */}
      <header className="sticky top-0 z-30 bg-[#F8F6F1]/95 backdrop-blur border-b border-stone-200">
        <div className="max-w-[1200px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-6">
          {/* Zone 1: Brand wordmark */}
          <button
            onClick={() => setActiveTab('pdf')}
            className="text-lg font-extrabold text-[#1E3A8A] whitespace-nowrap shrink-0 cursor-pointer"
          >
            {BOOK_META.title}
          </button>

          {/* Zone 2: Concise single-line nav links */}
          <nav className="hidden md:flex items-center gap-6 text-sm font-medium text-stone-600">
            {(
              [
                ['pdf', 'فایل PDF کتابچه'],
                ['lessons', 'مرور متنی درسنامه'],
                ['questions', 'بانک تست تعاملی'],
                ['tools', 'تحلیل و گوگل‌داکس'],
              ] as [AppTab, string][]
            ).map(([id, label]) => (
              <button
                key={id}
                onClick={() => setActiveTab(id)}
                className={`py-1 whitespace-nowrap shrink-0 transition-colors cursor-pointer ${
                  activeTab === id
                    ? 'text-[#1E3A8A] font-bold border-b-2 border-[#1E3A8A]'
                    : 'hover:text-stone-900'
                }`}
              >
                {label}
              </button>
            ))}
          </nav>

          {/* Zone 3: Direct real PDF download button */}
          <div className="shrink-0">
            <a
              href="/api/download-pdf"
              download={pdfMeta.downloadName}
              className="inline-flex items-center gap-2 px-4 py-2 text-xs font-bold text-white bg-[#1E3A8A] rounded-lg hover:bg-[#162d6b] transition-colors whitespace-nowrap shrink-0"
            >
              <Download className="w-3.5 h-3.5" />
              <span>دانلود PDF</span>
            </a>
          </div>
        </div>

        {/* Mobile compact nav row */}
        <nav className="md:hidden flex items-center gap-1 overflow-x-auto px-3 pb-2 border-t border-stone-200/70 pt-2">
          {(
            [
              ['pdf', 'فایل PDF'],
              ['lessons', 'درسنامه'],
              ['questions', 'تست و تشریحی'],
              ['tools', 'تحلیل و داکس'],
            ] as [AppTab, string][]
          ).map(([id, label]) => (
            <button
              key={id}
              onClick={() => setActiveTab(id)}
              className={`px-3 py-1.5 text-xs font-semibold rounded-md whitespace-nowrap shrink-0 cursor-pointer ${
                activeTab === id ? 'bg-[#1E3A8A] text-white' : 'text-stone-600'
              }`}
            >
              {label}
            </button>
          ))}
        </nav>
      </header>

      {/* Main Content */}
      <main className="flex-1 max-w-[1200px] w-full mx-auto px-4 sm:px-6 py-6 sm:py-8">
        {activeTab === 'pdf' && <RealPdfViewer />}
        {activeTab === 'lessons' && <LessonsReaderView />}
        {activeTab === 'questions' && <QuestionsBankView />}
        {activeTab === 'tools' && (
          <div className="space-y-8">
            <DocumentAnalyzer onSendToGoogleDocs={handleSendToDocs} />
            <GoogleDocsExport
              pendingAppend={pendingAppend}
              onClearPendingAppend={() => setPendingAppend(null)}
            />
          </div>
        )}
      </main>

      {/* Quiet Editorial Footer */}
      <footer className="border-t border-stone-200 mt-10 py-5 text-center text-xs text-stone-500">
        <span className="font-bold text-[#1E3A8A]">ساخته شده توسط ماهان همتا (Mahan Hamta)</span>
        <span className="mx-2 text-stone-300">·</span>
        <span>
          {BOOK_META.title} — نسخه واقعی PDF ({pdfMeta.totalPages} صفحه تمام‌صفحه A4 همراه سوال و پاسخ تاییدشده معلم)
        </span>
      </footer>
    </div>
  );
}
