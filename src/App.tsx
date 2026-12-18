import React, { useState } from 'react';
import { Printer } from 'lucide-react';
import { BookCover } from './components/BookCover';
import {
  DescriptiveBankSection,
  FormulaCheatSheet,
  LessonChapterCard,
  LessonsReaderView,
  McqBankSection,
  QuestionsBankView,
} from './components/StudyBookView';
import { DocumentAnalyzer } from './components/DocumentAnalyzer';
import { GoogleDocsExport } from './components/GoogleDocsExport';
import { BOOK_META, LESSON_SECTIONS } from './data/physicsBookPart1';

type AppTab = 'cover' | 'lessons' | 'questions' | 'tools';

export default function App() {
  const [activeTab, setActiveTab] = useState<AppTab>('cover');
  const [pendingAppend, setPendingAppend] = useState<{ title: string; content: string } | null>(null);

  const handlePrintPdf = () => {
    window.print();
  };

  const handleSendToDocs = (title: string, content: string) => {
    setPendingAppend({ title, content });
    setActiveTab('tools');
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#F8F6F1] text-[#1C1917]">
      {/* Strict 3-zone single-row Top Bar Contract */}
      <header className="no-print sticky top-0 z-30 bg-[#F8F6F1]/95 backdrop-blur border-b border-stone-200">
        <div className="max-w-[1160px] mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-8">
          {/* Zone 1: Brand wordmark (1 line) */}
          <button
            onClick={() => setActiveTab('cover')}
            className="text-lg font-extrabold text-[#1E3A8A] whitespace-nowrap shrink-0 cursor-pointer"
          >
            {BOOK_META.title}
          </button>

          {/* Zone 2: 4 concise single-line nav links */}
          <nav className="hidden md:flex items-center gap-6 text-sm font-medium text-stone-600">
            {(
              [
                ['cover', 'جلد و فهرست'],
                ['lessons', 'درسنامه کامل'],
                ['questions', 'بانک سوالات'],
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

          {/* Zone 3: 1 primary action */}
          <div className="shrink-0">
            <button
              onClick={handlePrintPdf}
              className="inline-flex items-center gap-2 px-4 py-2 text-xs font-semibold text-white bg-[#1E3A8A] rounded-lg hover:bg-[#1e3170] transition-colors whitespace-nowrap shrink-0 cursor-pointer"
            >
              <Printer className="w-3.5 h-3.5" />
              <span>خروجی PDF</span>
            </button>
          </div>
        </div>

        {/* Mobile compact nav row */}
        <nav className="md:hidden flex items-center gap-1 overflow-x-auto px-3 pb-2 border-t border-stone-200/70 pt-2">
          {(
            [
              ['cover', 'جلد'],
              ['lessons', 'درسنامه'],
              ['questions', 'سوالات'],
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

      {/* Main Interactive Workspace (Screen only) */}
      <main className="no-print flex-1 max-w-[1160px] w-full mx-auto px-4 sm:px-6 py-8">
        {activeTab === 'cover' && (
          <BookCover
            onOpenReader={() => setActiveTab('lessons')}
            onExportPdf={handlePrintPdf}
            onOpenDocs={() => setActiveTab('tools')}
          />
        )}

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

      {/* Complete Printable A4 Book (always prints FULL book regardless of active tab!) */}
      <div className="print-only print-show-answers print-sheet">
        <BookCover
          onOpenReader={() => undefined}
          onExportPdf={() => undefined}
          onOpenDocs={() => undefined}
        />
        <FormulaCheatSheet />
        {LESSON_SECTIONS.map((chapter) => (
          <LessonChapterCard key={`print_${chapter.id}`} chapter={chapter} />
        ))}
        <div className="print-page-break">
          <DescriptiveBankSection forceShowAnswers compactMode />
        </div>
        <McqBankSection forceShowAnswers compactMode />
      </div>

      {/* Quiet Editorial Footer */}
      <footer className="no-print border-t border-stone-200 mt-10 py-6 text-center text-xs text-stone-500">
        <span>{BOOK_META.title}</span>
        <span className="mx-2 text-stone-300">·</span>
        <span>استخراج و تدوین بدون تکرار از {BOOK_META.sourcePages} صفحه منبع آموزشی</span>
      </footer>
    </div>
  );
}
