// apps/web/src/components/NamePrompt.tsx
// First sign-in prompt (audit A2): the learner checks the full name (Google / GitHub may reverse Vietnamese names)
// and may choose a public name. Shown once per account until answered (name_confirmed); "Later" hides it for this tab.
"use client";

import { useState } from "react";
import { UserRound } from "lucide-react";
import { Spinner } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import { publicName } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import { setCachedUser, useUser } from "@/lib/useUser";

let dismissed = false; // "Later": not again until the next page load

const INPUT =
  "w-full rounded-lg border border-stone-300 bg-white px-3 py-2 text-sm text-stone-900 outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-100";

export function NamePrompt() {
  const user = useUser();
  const { t } = useI18n();
  const [hidden, setHidden] = useState(dismissed);
  const [full, setFull] = useState<string | null>(null);
  const [display, setDisplay] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  if (!user || user.consent_required || user.name_confirmed || hidden) return null;

  const fullValue = full ?? user.full_name;
  const displayValue = display ?? user.display_name;

  async function save(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      setCachedUser(await api.updateMe(fullValue.trim(), displayValue.trim()));
    } catch (err) {
      setError(err instanceof ApiError ? err.message : t("settings.saveError"));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="fixed inset-0 z-50 grid place-items-center bg-stone-900/50 p-4" role="dialog" aria-modal="true" aria-labelledby="name-prompt-title">
      <form onSubmit={save} className="w-full max-w-md rounded-2xl bg-white p-6 text-stone-800 shadow-2xl">
        <h2 id="name-prompt-title" className="flex items-center gap-2 text-lg font-bold text-stone-900">
          <UserRound className="h-5 w-5 text-brand-600" /> {t("name.title")}
        </h2>
        <p className="mt-1 text-sm text-stone-600">{t("name.body")}</p>
        <label className="mt-4 block">
          <span className="mb-1 block text-sm font-medium text-stone-700">{t("name.full")}</span>
          <input value={fullValue} onChange={(e) => setFull(e.target.value)} maxLength={120} required autoFocus className={INPUT} />
          <span className="mt-1 block text-xs text-stone-500">{t("name.fullHint")}</span>
        </label>
        <label className="mt-3 block">
          <span className="mb-1 block text-sm font-medium text-stone-700">{t("name.display")}</span>
          <input value={displayValue} onChange={(e) => setDisplay(e.target.value)} maxLength={40} className={INPUT} placeholder={publicName(fullValue)} />
          <span className="mt-1 block text-xs text-stone-500">{t("name.displayHint")}</span>
        </label>
        <p className="mt-3 rounded-lg bg-brand-50 px-3 py-2 text-sm text-brand-900">
          {t("name.preview")} <b>{publicName(fullValue, displayValue)}</b>
        </p>
        {error && <p className="mt-2 text-sm text-rose-600">{error}</p>}
        <div className="mt-5 flex justify-end gap-2">
          <button
            type="button"
            onClick={() => {
              dismissed = true;
              setHidden(true);
            }}
            className="rounded-lg px-4 py-2 text-sm font-semibold text-stone-600 hover:bg-stone-100"
          >
            {t("name.later")}
          </button>
          <button disabled={busy || !fullValue.trim()} className="flex items-center gap-2 rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white disabled:opacity-50">
            {busy && <Spinner />} {t("name.save")}
          </button>
        </div>
      </form>
    </div>
  );
}
