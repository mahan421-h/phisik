import React, { useRef, useState } from 'react';
import { Upload, FileText, Loader2, Send, AlertCircle, Copy, Check } from 'lucide-react';
import type { AnalyzedDocumentResult } from '../types/studyBook';

interface DocumentAnalyzerProps {
  onSendToGoogleDocs?: (title: string, content: string) => void;
}

export function DocumentAnalyzer({ onSendToGoogleDocs }: DocumentAnalyzerProps) {
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [focus, setFocus] = useState('');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<AnalyzedDocumentResult | null>(null);
  const [copied, setCopied] = useState(false);

  // Follow-up grounded Q&A
  const [question, setQuestion] = useState('');
  const [isAsking, setIsAsking] = useState(false);
  const [qaHistory, setQaHistory] = useState<{ q: string; a: string }[]>([]);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setSelectedFile(file);
    setError(null);
  };

  const handleAnalyze = async () => {
    if (!selectedFile) {
      setError('لطفاً ابتدا یک فایل PDF، Word، Excel یا PowerPoint انتخاب کنید.');
      return;
    }
    setIsAnalyzing(true);
    setError(null);
    setResult(null);
    setQaHistory([]);

    try {
      const formData = new FormData();
      formData.append('file', selectedFile);
      if (focus.trim()) formData.append('focus', focus.trim());

      const res = await fetch('/api/analyze-document', {
        method: 'POST',
        body: formData,
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || 'خطا در تحلیل فایل');
      }
      setResult(data as AnalyzedDocumentResult);
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : 'خطای ارتباط با سرور');
    } finally {
      setIsAnalyzing(false);
    }
  };

  const handleAsk = async () => {
    if (!question.trim() || !selectedFile) return;
    const currentQ = question.trim();
    setQuestion('');
    setIsAsking(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('file', selectedFile);
      formData.append('question', currentQ);
      if (result) {
        formData.append(
          'context',
          `${result.summary}\n\nنکات کلیدی:\n${result.keyPoints.join('\n')}`
        );
      }

      const res = await fetch('/api/ask-document', {
        method: 'POST',
        body: formData,
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || 'خطا در دریافت پاسخ');
      }
      setQaHistory((prev) => [...prev, { q: currentQ, a: data.answer }]);
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : 'خطا در پرسش از فایل');
    } finally {
      setIsAsking(false);
    }
  };

  const buildResultText = (r: AnalyzedDocumentResult) => {
    const lines = [
      `تحلیل فایل: ${r.fileName}`,
      '',
      'خلاصه جامع:',
      r.summary,
      '',
      'نکات کلیدی:',
      ...r.keyPoints.map((k) => `• ${k}`),
      '',
      'فرمول‌ها:',
      ...r.formulas.map((f) => `• ${f.expression} — ${f.description}`),
      '',
      'سوالات استخراج‌شده:',
      ...r.extractedQuestions.map(
        (q, i) => `${i + 1}) [${q.type}] ${q.question}${q.answerHint ? `\n   راهنما: ${q.answerHint}` : ''}`
      ),
      '',
      `یادداشت تکراری‌ها: ${r.duplicatesNote}`,
    ];
    return lines.join('\n');
  };

  const handleCopy = async () => {
    if (!result) return;
    await navigator.clipboard.writeText(buildResultText(result));
    setCopied(true);
    setTimeout(() => setCopied(false), 1800);
  };

  return (
    <section className="bg-white border border-stone-200 p-6 sm:p-8 rounded-xl space-y-6">
      <header className="pb-4 border-b border-stone-200">
        <h2 className="text-xl sm:text-2xl font-extrabold text-[#18181B]">
          تحلیل و استخراج متن از فایل‌های جدید (PDF، Word، Excel، PowerPoint)
        </h2>
        <p className="text-sm text-stone-600 mt-1 leading-relaxed">
          اگر جزوه یا نمونه سوال جدیدی دارید، آن را بارگذاری کنید تا متن‌های داخل تصاویر، نکات کلیدی، فرمول‌ها و سوالات استخراج شوند و بتوانید مستقیماً دربارهٔ محتوای فایل سوال بپرسید.
        </p>
      </header>

      {/* Upload Zone */}
      <div className="space-y-4">
        <div
          onClick={() => fileInputRef.current?.click()}
          className="border-2 border-dashed border-stone-300 rounded-xl p-6 sm:p-8 text-center bg-[#FAFAF7] hover:border-[#1E3A8A] transition-colors cursor-pointer"
        >
          <input
            ref={fileInputRef}
            type="file"
            accept=".pdf,.docx,.doc,.xlsx,.xls,.pptx,.ppt,.txt,.csv,.png,.jpg,.jpeg,.webp"
            onChange={handleFileChange}
            className="hidden"
          />
          <Upload className="w-7 h-7 text-[#1E3A8A] mx-auto mb-2.5" />
          {selectedFile ? (
            <div className="space-y-1">
              <div className="text-sm font-bold text-stone-900">{selectedFile.name}</div>
              <div className="text-xs text-stone-500 tabular-nums">
                {(selectedFile.size / 1024 / 1024).toFixed(2)} مگابایت · برای تغییر فایل کلیک کنید
              </div>
            </div>
          ) : (
            <div className="space-y-1">
              <div className="text-sm font-bold text-stone-800">انتخاب فایل برای تحلیل</div>
              <div className="text-xs text-stone-500">
                پشتیبانی از PDF (`.pdf`)، Word (`.docx`)، Excel (`.xlsx`)، PowerPoint (`.pptx`) و تصاویر اسکن‌شده
              </div>
            </div>
          )}
        </div>

        <div className="flex flex-col sm:flex-row gap-3">
          <input
            type="text"
            value={focus}
            onChange={(e) => setFocus(e.target.value)}
            placeholder="تمرکز دلخواه (مثلاً: فقط سوالات مدار سری و موازی را جدا کن)"
            className="flex-1 px-4 py-2.5 text-sm border border-stone-200 rounded-lg bg-[#FAFAF7] focus:outline-none focus:border-[#1E3A8A]"
          />
          <button
            onClick={handleAnalyze}
            disabled={isAnalyzing || !selectedFile}
            className="inline-flex items-center justify-center gap-2 px-6 py-2.5 bg-[#1E3A8A] text-white text-sm font-semibold rounded-lg hover:bg-[#1e3170] disabled:opacity-50 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            {isAnalyzing ? <Loader2 className="w-4 h-4 animate-spin" /> : <FileText className="w-4 h-4" />}
            <span>{isAnalyzing ? 'در حال تحلیل فایل...' : 'تحلیل و استخراج'}</span>
          </button>
        </div>
      </div>

      {error && (
        <div className="flex items-start gap-2 p-3.5 rounded-lg border border-rose-200 bg-rose-50 text-rose-900 text-xs sm:text-sm">
          <AlertCircle className="w-4 h-4 shrink-0 mt-0.5" />
          <span>{error}</span>
        </div>
      )}

      {result && (
        <div className="space-y-6 pt-4 border-t border-stone-200">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <h3 className="text-base font-bold text-[#1E3A8A]">نتیجه تحلیل: {result.fileName}</h3>
            <div className="flex items-center gap-2">
              <button
                onClick={handleCopy}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-semibold border border-stone-300 rounded-lg hover:bg-stone-50 cursor-pointer"
              >
                {copied ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5" />}
                <span>{copied ? 'کپی شد' : 'کپی متن'}</span>
              </button>
              {onSendToGoogleDocs && (
                <button
                  onClick={() => onSendToGoogleDocs(`تحلیل ${result.fileName}`, buildResultText(result))}
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-semibold bg-[#B45309] text-white rounded-lg hover:bg-[#92400e] cursor-pointer"
                >
                  <FileText className="w-3.5 h-3.5" />
                  <span>ارسال به Google Docs</span>
                </button>
              )}
            </div>
          </div>

          <div className="space-y-2">
            <h4 className="text-sm font-bold text-stone-900">خلاصه جامع</h4>
            <p className="text-sm leading-[1.85] text-stone-700 bg-[#FAFAF7] border border-stone-200 rounded-lg p-4 whitespace-pre-line">
              {result.summary}
            </p>
          </div>

          {result.keyPoints.length > 0 && (
            <div className="space-y-2">
              <h4 className="text-sm font-bold text-stone-900">نکات کلیدی ({result.keyPoints.length})</h4>
              <ul className="space-y-1.5 pr-5 list-disc marker:text-[#1E3A8A] text-sm text-stone-700 leading-[1.8]">
                {result.keyPoints.map((pt, i) => (
                  <li key={i}>{pt}</li>
                ))}
              </ul>
            </div>
          )}

          {result.formulas.length > 0 && (
            <div className="space-y-2">
              <h4 className="text-sm font-bold text-stone-900">فرمول‌های استخراج‌شده</h4>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {result.formulas.map((f, i) => (
                  <div key={i} className="p-3.5 rounded-lg border border-stone-200 bg-[#FAFAF7] space-y-1.5">
                    <div className="math-expr font-bold text-[#1E3A8A] text-base">{f.expression}</div>
                    <div className="text-xs text-stone-600">{f.description}</div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {result.extractedQuestions.length > 0 && (
            <div className="space-y-2">
              <h4 className="text-sm font-bold text-stone-900">سوالات استخراج‌شده ({result.extractedQuestions.length})</h4>
              <div className="divide-y divide-stone-200 border border-stone-200 rounded-lg bg-white">
                {result.extractedQuestions.map((q, i) => (
                  <div key={i} className="p-3.5 space-y-1">
                    <div className="text-xs font-semibold text-[#B45309]">{i + 1}. {q.type}</div>
                    <div className="text-sm text-stone-900 leading-[1.8]">{q.question}</div>
                    {q.answerHint && (
                      <div className="text-xs text-emerald-800 bg-emerald-50 border border-emerald-200 rounded px-2.5 py-1.5 mt-1">
                        راهنما: {q.answerHint}
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>
          )}

          {result.duplicatesNote && (
            <div className="text-xs text-stone-600 bg-stone-50 border border-stone-200 rounded-lg p-3">
              <strong>گزارش موارد تکراری:</strong> {result.duplicatesNote}
            </div>
          )}

          {/* Grounded Q&A */}
          <div className="pt-4 border-t border-stone-200 space-y-3">
            <h4 className="text-sm font-bold text-stone-900">پرسش و پاسخ مستقیم بر اساس این فایل</h4>
            {qaHistory.length > 0 && (
              <div className="space-y-3">
                {qaHistory.map((item, idx) => (
                  <div key={idx} className="p-3.5 rounded-lg border border-stone-200 bg-[#FAFAF7] space-y-1.5">
                    <div className="text-xs font-bold text-[#1E3A8A]">سوال: {item.q}</div>
                    <div className="text-sm text-stone-800 leading-[1.8] whitespace-pre-line">{item.a}</div>
                  </div>
                ))}
              </div>
            )}
            <div className="flex gap-2">
              <input
                type="text"
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && handleAsk()}
                placeholder="مثلاً: پاسخ سوال سوم این فایل را گام‌به‌گام توضیح بده..."
                className="flex-1 px-4 py-2 text-sm border border-stone-200 rounded-lg bg-[#FAFAF7] focus:outline-none focus:border-[#1E3A8A]"
              />
              <button
                onClick={handleAsk}
                disabled={isAsking || !question.trim()}
                className="inline-flex items-center gap-1.5 px-4 py-2 bg-[#1E3A8A] text-white text-xs font-semibold rounded-lg hover:bg-[#1e3170] disabled:opacity-50 whitespace-nowrap shrink-0 cursor-pointer"
              >
                {isAsking ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Send className="w-3.5 h-3.5" />}
                <span>پرسیدن</span>
              </button>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
