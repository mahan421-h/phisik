import React, { useEffect, useState } from 'react';
import type { User } from 'firebase/auth';
import {
  FileText,
  ExternalLink,
  Loader2,
  LogOut,
  CheckCircle2,
  AlertCircle,
  Download,
} from 'lucide-react';
import {
  clearAccessToken,
  googleSignIn,
  initAuth,
  logoutGoogle,
} from '../lib/firebaseAuth';
import {
  appendSummaryToExistingGoogleDoc,
  createPhysicsGoogleDoc,
  readGoogleDocTitle,
  type CreatedGoogleDoc,
} from '../lib/googleDocsBuilder';
import {
  DEFAULT_EXPORT_SELECTION,
  serializeStudyBookToText,
  type ExportSectionSelection,
} from '../lib/studyBookText';

interface GoogleDocsExportProps {
  pendingAppend?: { title: string; content: string } | null;
  onClearPendingAppend?: () => void;
}

function extractDocId(input: string): string {
  const trimmed = input.trim();
  const match = trimmed.match(/\/document\/d\/([a-zA-Z0-9_-]+)/);
  return match ? match[1] : trimmed;
}

export function GoogleDocsExport({ pendingAppend, onClearPendingAppend }: GoogleDocsExportProps) {
  const [isCheckingAuth, setIsCheckingAuth] = useState(true);
  const [needsAuth, setNeedsAuth] = useState(true);
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [isSigningIn, setIsSigningIn] = useState(false);
  const [authNotice, setAuthNotice] = useState<string | null>(null);

  const [docTitle, setDocTitle] = useState('فصل نه فیزیک هشتم — جزوه جامع');
  const [selection, setSelection] = useState<ExportSectionSelection>(DEFAULT_EXPORT_SELECTION);
  const [isExporting, setIsExporting] = useState(false);
  const [exportError, setExportError] = useState<string | null>(null);
  const [createdDocs, setCreatedDocs] = useState<CreatedGoogleDoc[]>([]);

  // Existing doc read & confirmed append
  const [existingDocInput, setExistingDocInput] = useState('');
  const [loadedDoc, setLoadedDoc] = useState<{ documentId: string; title: string; url: string } | null>(null);
  const [isLoadingDoc, setIsLoadingDoc] = useState(false);
  const [confirmAppendOpen, setConfirmAppendOpen] = useState(false);
  const [appendSuccess, setAppendSuccess] = useState<string | null>(null);

  useEffect(() => {
    const unsubscribe = initAuth(
      (signedInUser, accessToken) => {
        setUser(signedInUser);
        setToken(accessToken);
        setNeedsAuth(false);
        setIsCheckingAuth(false);
      },
      () => {
        setUser(null);
        setToken(null);
        setNeedsAuth(true);
        setIsCheckingAuth(false);
      }
    );
    return unsubscribe;
  }, []);

  const handleLogin = async () => {
    setIsSigningIn(true);
    setAuthNotice(null);
    try {
      const res = await googleSignIn();
      if (res) {
        setUser(res.user);
        setToken(res.accessToken);
        setNeedsAuth(false);
      }
    } catch {
      setAuthNotice('ورود به حساب Google انجام نشد یا پنجره مسدود شد. لطفاً اجازه باز شدن پنجره را بدهید و دوباره تلاش کنید.');
    } finally {
      setIsSigningIn(false);
    }
  };

  const handleLogout = async () => {
    await logoutGoogle();
    setUser(null);
    setToken(null);
    setNeedsAuth(true);
    setCreatedDocs([]);
    setLoadedDoc(null);
  };

  const handleAuthExpired = (err: unknown) => {
    const status = (err as { status?: number })?.status;
    if (status === 401) {
      clearAccessToken();
      setToken(null);
      setNeedsAuth(true);
      setAuthNotice('نشست Google منقضی شده است. لطفاً دوباره وارد شوید.');
    }
  };

  const handleExportNewDoc = async () => {
    if (!token) {
      setNeedsAuth(true);
      return;
    }
    setIsExporting(true);
    setExportError(null);
    setAppendSuccess(null);
    try {
      const created = await createPhysicsGoogleDoc(token, docTitle.trim() || 'فصل نه فیزیک هشتم', selection);
      setCreatedDocs((prev) => [created, ...prev]);
    } catch (err: unknown) {
      handleAuthExpired(err);
      setExportError(err instanceof Error ? err.message : 'خطا در ساخت سند Google Docs');
    } finally {
      setIsExporting(false);
    }
  };

  const handleDownloadTxt = () => {
    const text = serializeStudyBookToText(selection);
    const blob = new Blob([text], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'فصل-نه-فیزیک-هشتم.txt';
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleLookupDoc = async () => {
    if (!token || !existingDocInput.trim()) return;
    setIsLoadingDoc(true);
    setExportError(null);
    setLoadedDoc(null);
    try {
      const info = await readGoogleDocTitle(token, extractDocId(existingDocInput));
      setLoadedDoc(info);
    } catch (err: unknown) {
      handleAuthExpired(err);
      setExportError(err instanceof Error ? err.message : 'یافتن سند در Google Docs ناموفق بود.');
    } finally {
      setIsLoadingDoc(false);
    }
  };

  const handleConfirmedAppend = async () => {
    if (!token || !loadedDoc) return;
    setConfirmAppendOpen(false);
    setIsExporting(true);
    setExportError(null);
    setAppendSuccess(null);
    try {
      const heading = pendingAppend ? pendingAppend.title : docTitle.trim() || 'بخش جدید جزوه فصل نه';
      const body = pendingAppend ? pendingAppend.content : serializeStudyBookToText(selection);
      await appendSummaryToExistingGoogleDoc(token, loadedDoc.documentId, heading, body);
      setAppendSuccess(`محتوا با موفقیت به سند «${loadedDoc.title}» اضافه شد.`);
      onClearPendingAppend?.();
    } catch (err: unknown) {
      handleAuthExpired(err);
      setExportError(err instanceof Error ? err.message : 'خطا در به‌روزرسانی سند');
    } finally {
      setIsExporting(false);
    }
  };

  const toggleKey = (k: keyof ExportSectionSelection) => {
    setSelection((prev) => ({ ...prev, [k]: !prev[k] }));
  };

  return (
    <section className="bg-white border border-stone-200 p-6 sm:p-8 rounded-xl space-y-6">
      <header className="pb-4 border-b border-stone-200 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-xl sm:text-2xl font-extrabold text-[#18181B]">
            ذخیره و ویرایش در Google Docs
          </h2>
          <p className="text-sm text-stone-600 mt-1">
            کل جزوه «فصل نه فیزیک هشتم» یا نتایج تحلیل فایل‌های جدید را با فرمت راست‌به‌چپ مستقیماً در Google Docs ذخیره کنید.
          </p>
        </div>

        <button
          onClick={handleDownloadTxt}
          className="inline-flex items-center gap-2 px-4 py-2 text-xs font-semibold border border-stone-300 rounded-lg hover:bg-stone-50 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
        >
          <Download className="w-3.5 h-3.5" />
          <span>دانلود فایل متنی (.txt)</span>
        </button>
      </header>

      {isCheckingAuth ? (
        <div className="py-10 flex items-center justify-center gap-2 text-sm text-stone-500">
          <Loader2 className="w-4 h-4 animate-spin" />
          <span>در حال بررسی وضعیت اتصال...</span>
        </div>
      ) : needsAuth ? (
        <div className="p-6 sm:p-8 rounded-xl border border-stone-200 bg-[#FAFAF7] text-center space-y-4">
          <FileText className="w-8 h-8 text-[#1E3A8A] mx-auto" />
          <h3 className="text-base font-bold text-stone-900">اتصال به حساب Google برای استفاده از Google Docs</h3>
          <p className="text-sm text-stone-600 max-w-lg mx-auto leading-relaxed">
            با ورود به حساب Google، این برنامه با اجازهٔ شما به Google Docs متصل می‌شود تا بتوانید سند جدید بسازید یا مطالب را به اسناد خود اضافه کنید.
          </p>

          {authNotice && (
            <div className="max-w-md mx-auto p-3 rounded-lg bg-amber-50 border border-amber-200 text-xs text-amber-900">
              {authNotice}
            </div>
          )}

          <div className="flex justify-center pt-1">
            <button
              type="button"
              onClick={handleLogin}
              disabled={isSigningIn}
              className="gsi-material-button"
            >
              <div className="gsi-material-button-content-wrapper">
                <div className="gsi-material-button-icon">
                  <svg version="1.1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" style={{ display: 'block' }}>
                    <path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"></path>
                    <path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"></path>
                    <path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"></path>
                    <path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"></path>
                    <path fill="none" d="M0 0h48v48H0z"></path>
                  </svg>
                </div>
                <span className="gsi-material-button-contents">
                  {isSigningIn ? 'در حال اتصال...' : 'Sign in with Google'}
                </span>
              </div>
            </button>
          </div>
        </div>
      ) : (
        <div className="space-y-6">
          {/* Connected account row */}
          <div className="flex flex-wrap items-center justify-between gap-3 p-3.5 rounded-lg border border-stone-200 bg-[#FAFAF7] text-xs">
            <div className="text-stone-700">
              متصل با حساب <strong className="text-stone-900">{user?.email || user?.displayName}</strong>
            </div>
            <button
              onClick={handleLogout}
              className="inline-flex items-center gap-1.5 text-stone-600 hover:text-rose-700 font-semibold cursor-pointer"
            >
              <LogOut className="w-3.5 h-3.5" />
              <span>خروج از حساب</span>
            </button>
          </div>

          {pendingAppend && (
            <div className="p-3.5 rounded-lg border border-amber-200 bg-amber-50 text-xs text-amber-950 flex flex-wrap items-center justify-between gap-2">
              <span>محتوای تحلیل‌شده آماده افزودن به سند: <strong>{pendingAppend.title}</strong></span>
              <button
                onClick={onClearPendingAppend}
                className="underline font-semibold cursor-pointer"
              >
                لغو
              </button>
            </div>
          )}

          {/* Create new Google Doc */}
          <div className="space-y-4">
            <h3 className="text-sm font-bold text-stone-900">ساخت سند جدید در Google Docs</h3>
            <div className="flex flex-col sm:flex-row gap-3">
              <input
                type="text"
                value={docTitle}
                onChange={(e) => setDocTitle(e.target.value)}
                className="flex-1 px-4 py-2.5 text-sm border border-stone-200 rounded-lg bg-[#FAFAF7] focus:outline-none focus:border-[#1E3A8A]"
              />
              <button
                onClick={handleExportNewDoc}
                disabled={isExporting}
                className="inline-flex items-center justify-center gap-2 px-6 py-2.5 bg-[#1E3A8A] text-white text-sm font-semibold rounded-lg hover:bg-[#1e3170] disabled:opacity-50 transition-colors whitespace-nowrap shrink-0 cursor-pointer"
              >
                {isExporting ? <Loader2 className="w-4 h-4 animate-spin" /> : <FileText className="w-4 h-4" />}
                <span>{isExporting ? 'در حال ایجاد سند...' : 'ایجاد سند Google Docs'}</span>
              </button>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-3 gap-2 text-xs text-stone-700">
              {(
                [
                  ['coverAndSummary', 'جلد و گزارش پالایش'],
                  ['formulas', 'تقلب‌نامه ۱۲ فرمول'],
                  ['lessons', 'درسنامه کامل ۷ فصل'],
                  ['descriptive', 'سوالات تشریحی و امتحانی'],
                  ['mcq', 'تست‌های ۹۰ + خیلی سبز'],
                  ['answers', 'همراه با پاسخنامه تشریحی'],
                ] as [keyof ExportSectionSelection, string][]
              ).map(([key, label]) => (
                <label
                  key={key}
                  className="flex items-center gap-2 p-2.5 rounded-lg border border-stone-200 bg-[#FAFAF7] cursor-pointer"
                >
                  <input
                    type="checkbox"
                    checked={selection[key]}
                    onChange={() => toggleKey(key)}
                    className="accent-[#1E3A8A]"
                  />
                  <span>{label}</span>
                </label>
              ))}
            </div>
          </div>

          {exportError && (
            <div className="flex items-start gap-2 p-3.5 rounded-lg border border-rose-200 bg-rose-50 text-rose-900 text-xs">
              <AlertCircle className="w-4 h-4 shrink-0 mt-0.5" />
              <span>{exportError}</span>
            </div>
          )}

          {appendSuccess && (
            <div className="flex items-center gap-2 p-3.5 rounded-lg border border-emerald-200 bg-emerald-50 text-emerald-900 text-xs">
              <CheckCircle2 className="w-4 h-4 shrink-0" />
              <span>{appendSuccess}</span>
            </div>
          )}

          {createdDocs.length > 0 && (
            <div className="space-y-2 pt-2 border-t border-stone-200">
              <h4 className="text-xs font-bold text-stone-700">اسناد ایجادشده در این نشست</h4>
              <div className="divide-y divide-stone-200 border border-stone-200 rounded-lg">
                {createdDocs.map((d) => (
                  <div key={d.documentId} className="p-3 flex flex-wrap items-center justify-between gap-2 text-xs">
                    <div>
                      <div className="font-bold text-stone-900">{d.title}</div>
                      <div className="text-stone-500 tabular-nums">
                        {d.createdAt} · {d.characterCount.toLocaleString('fa-IR')} نویسه
                      </div>
                    </div>
                    <a
                      href={d.url}
                      target="_blank"
                      rel="noreferrer"
                      className="inline-flex items-center gap-1 text-[#1E3A8A] font-semibold hover:underline"
                    >
                      <span>باز کردن در Google Docs</span>
                      <ExternalLink className="w-3.5 h-3.5" />
                    </a>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Append to existing doc with mandatory confirmation modal */}
          <div className="pt-5 border-t border-stone-200 space-y-3">
            <h3 className="text-sm font-bold text-stone-900">افزودن مطالب به یک سند موجود Google Docs</h3>
            <div className="flex flex-col sm:flex-row gap-2">
              <input
                type="text"
                value={existingDocInput}
                onChange={(e) => setExistingDocInput(e.target.value)}
                placeholder="لینک یا شناسه (Document ID) سند Google Docs را وارد کنید..."
                className="flex-1 px-4 py-2 text-sm border border-stone-200 rounded-lg bg-[#FAFAF7] focus:outline-none focus:border-[#1E3A8A]"
              />
              <button
                onClick={handleLookupDoc}
                disabled={isLoadingDoc || !existingDocInput.trim()}
                className="px-4 py-2 text-xs font-semibold border border-stone-300 rounded-lg hover:bg-stone-50 disabled:opacity-50 whitespace-nowrap shrink-0 cursor-pointer"
              >
                {isLoadingDoc ? 'در حال بررسی...' : 'بررسی سند'}
              </button>
            </div>

            {loadedDoc && (
              <div className="p-3.5 rounded-lg border border-stone-200 bg-[#FAFAF7] flex flex-wrap items-center justify-between gap-3 text-xs">
                <div>
                  <span className="text-stone-500">سند انتخاب‌شده: </span>
                  <strong className="text-stone-900">{loadedDoc.title}</strong>
                </div>
                <button
                  onClick={() => setConfirmAppendOpen(true)}
                  className="px-4 py-1.5 bg-[#B45309] text-white font-semibold rounded-lg hover:bg-[#92400e] cursor-pointer"
                >
                  افزودن به انتهای این سند
                </button>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Explicit user confirmation dialog for mutating existing Google Doc */}
      {confirmAppendOpen && loadedDoc && (
        <div className="fixed inset-0 z-50 bg-black/45 flex items-center justify-center p-4">
          <div className="bg-white border border-stone-200 rounded-xl max-w-md w-full p-6 space-y-4 shadow-xl">
            <h3 className="text-base font-bold text-stone-900">تأیید ویرایش سند Google Docs</h3>
            <p className="text-sm text-stone-700 leading-relaxed">
              آیا مطمئن هستید که می‌خواهید{' '}
              <strong>
                {pendingAppend ? `نتیجه تحلیل «${pendingAppend.title}»` : 'بخش‌های انتخاب‌شده جزوه «فصل نه فیزیک هشتم»'}
              </strong>{' '}
              را به انتهای سند <strong>«{loadedDoc.title}»</strong> اضافه کنید؟ این عمل محتوای سند شما را در Google Docs تغییر می‌دهد.
            </p>
            <div className="flex items-center justify-end gap-2 pt-2">
              <button
                onClick={() => setConfirmAppendOpen(false)}
                className="px-4 py-2 text-xs font-semibold border border-stone-300 rounded-lg hover:bg-stone-50 cursor-pointer"
              >
                انصراف
              </button>
              <button
                onClick={handleConfirmedAppend}
                className="px-4 py-2 text-xs font-semibold bg-[#1E3A8A] text-white rounded-lg hover:bg-[#1e3170] cursor-pointer"
              >
                تأیید و افزودن
              </button>
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
