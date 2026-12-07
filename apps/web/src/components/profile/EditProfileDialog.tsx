// apps/web/src/components/profile/EditProfileDialog.tsx
// "Edit profile" (2026-12-03): profile photo (upload / remove), cover (drawn template or own image, 2026-12-07),
// full name and public display name in one dialog. Photo and cover are cropped and resized in the browser
// (photo.ts) and saved at once; names are saved with "Save".
"use client";

import { useEffect, useRef, useState } from "react";
import { Camera, Check, ImagePlus, Loader2, Trash2, X } from "lucide-react";
import clsx from "clsx";
import { COVER_TEMPLATES, CoverArt, ProfileCover } from "@/components/profile/covers";
import { UserAvatar } from "@/components/profile/UserAvatar";
import { PhotoError, prepareAvatar, prepareCover } from "@/components/profile/photo";
import { api } from "@/lib/api/client";
import type { CoverTemplate, User } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";
import { setCachedUser } from "@/lib/useUser";

export function EditProfileDialog({ user, onClose }: { user: User; onClose: () => void }) {
  const { t } = useI18n();
  const file = useRef<HTMLInputElement>(null);
  const coverFile = useRef<HTMLInputElement>(null);
  const [fullName, setFullName] = useState(user.full_name);
  const [displayName, setDisplayName] = useState(user.display_name);
  const [busy, setBusy] = useState<"photo" | "cover" | "save" | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [onClose]);

  async function pick(f: File | undefined) {
    if (!f) return;
    setError(null);
    setBusy("photo");
    try {
      setCachedUser(await api.uploadAvatar(await prepareAvatar(f)));
    } catch (e) {
      setError(photoError(e));
    } finally {
      setBusy(null);
      if (file.current) file.current.value = "";
    }
  }

  function photoError(e: unknown): string {
    const code = e instanceof PhotoError ? e.message : "";
    return code === "type" ? t("profile.photoErrType") : code === "size" ? t("profile.photoErrSize") : code ? t("profile.photoErrRead") : (e as Error).message;
  }

  async function pickCover(f: File | undefined) {
    if (!f) return;
    setError(null);
    setBusy("cover");
    try {
      setCachedUser(await api.uploadCover(await prepareCover(f)));
    } catch (e) {
      setError(photoError(e));
    } finally {
      setBusy(null);
      if (coverFile.current) coverFile.current.value = "";
    }
  }

  async function chooseTemplate(id: CoverTemplate) {
    if (busy || (id === user.cover_template && !user.cover_version)) return;
    setError(null);
    setBusy("cover");
    try {
      setCachedUser(await api.setCoverTemplate(id));
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(null);
    }
  }

  async function removePhoto() {
    setError(null);
    setBusy("photo");
    try {
      setCachedUser(await api.deleteAvatar());
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(null);
    }
  }

  async function save() {
    if (!fullName.trim()) return setError(t("profile.nameRequired"));
    setError(null);
    setBusy("save");
    try {
      setCachedUser(await api.updateMe(fullName.trim(), displayName.trim()));
      onClose();
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(null);
    }
  }

  return (
    <div className="fixed inset-0 z-50 grid place-items-center bg-stone-900/50 p-4" role="dialog" aria-modal="true" aria-labelledby="edit-profile-title">
      <div className="max-h-[92vh] w-full max-w-xl overflow-y-auto rounded-2xl bg-white p-6 shadow-2xl">
        <div className="flex items-center justify-between">
          <h2 id="edit-profile-title" className="text-lg font-bold text-stone-900">
            {t("profile.edit")}
          </h2>
          <button onClick={onClose} className="rounded-lg p-1 text-stone-400 hover:bg-stone-100 hover:text-stone-700" aria-label={t("cert.close")}>
            <X className="h-5 w-5" />
          </button>
        </div>

        <div className="mt-5 flex items-center gap-4">
          <div className="relative">
            <UserAvatar user={user} className="h-20 w-20 ring-2 ring-stone-100" textClassName="text-2xl" />
            {busy === "photo" && (
              <span className="absolute inset-0 grid place-items-center rounded-full bg-white/70">
                <Loader2 className="h-5 w-5 animate-spin text-brand-700" />
              </span>
            )}
          </div>
          <div className="space-y-2">
            <div className="flex flex-wrap gap-2">
              <button
                onClick={() => file.current?.click()}
                disabled={busy !== null}
                className="flex items-center gap-1.5 rounded-lg bg-brand-gradient px-3 py-1.5 text-sm font-semibold text-white disabled:opacity-60"
              >
                <Camera className="h-4 w-4" /> {t(user.avatar_version ? "profile.changePhoto" : "profile.uploadPhoto")}
              </button>
              {user.avatar_version && (
                <button
                  onClick={() => void removePhoto()}
                  disabled={busy !== null}
                  className="flex items-center gap-1.5 rounded-lg border border-stone-300 px-3 py-1.5 text-sm font-semibold text-stone-700 hover:bg-stone-50 disabled:opacity-60"
                >
                  <Trash2 className="h-4 w-4" /> {t("profile.removePhoto")}
                </button>
              )}
            </div>
            <p className="text-xs text-stone-500">{t("profile.photoHint")}</p>
          </div>
          <input ref={file} type="file" accept="image/*" className="hidden" onChange={(e) => void pick(e.target.files?.[0])} />
        </div>

        {/* Cover: preview, own image, or one of the drawn templates */}
        <div className="mt-6">
          <div className="flex items-center justify-between gap-3">
            <span className="text-sm font-medium text-stone-700">{t("cover.title")}</span>
            <button
              onClick={() => coverFile.current?.click()}
              disabled={busy !== null}
              className="flex items-center gap-1.5 rounded-lg border border-stone-300 px-3 py-1.5 text-xs font-semibold text-stone-700 hover:bg-stone-50 disabled:opacity-60"
            >
              <ImagePlus className="h-4 w-4" /> {t(user.cover_version ? "cover.change" : "cover.upload")}
            </button>
            <input ref={coverFile} type="file" accept="image/*" className="hidden" onChange={(e) => void pickCover(e.target.files?.[0])} />
          </div>
          <div className="relative mt-2 overflow-hidden rounded-xl ring-1 ring-stone-200">
            <ProfileCover user={user} className="h-24" />
            {busy === "cover" && (
              <span className="absolute inset-0 grid place-items-center bg-white/60">
                <Loader2 className="h-5 w-5 animate-spin text-brand-700" />
              </span>
            )}
          </div>
          <p className="mt-1.5 text-xs text-stone-500">{t("cover.hint")}</p>
          <div className="mt-3 grid grid-cols-3 gap-2">
            {COVER_TEMPLATES.map((c) => {
              const active = !user.cover_version && user.cover_template === c.id;
              return (
                <button
                  key={c.id}
                  type="button"
                  onClick={() => void chooseTemplate(c.id)}
                  disabled={busy !== null}
                  aria-pressed={active}
                  className={clsx(
                    "group relative overflow-hidden rounded-lg text-left ring-2 transition disabled:opacity-60",
                    active ? "ring-brand-500" : "ring-transparent hover:ring-stone-300",
                  )}
                >
                  <CoverArt template={c.id} className="block h-12 w-full" />
                  <span className="block bg-white px-2 py-1 text-[11px] font-medium text-stone-600">{t(c.label)}</span>
                  {active && (
                    <span className="absolute right-1 top-1 grid h-5 w-5 place-items-center rounded-full bg-brand-600 text-white">
                      <Check className="h-3 w-3" />
                    </span>
                  )}
                </button>
              );
            })}
          </div>
        </div>

        <label className="mt-5 block text-sm font-medium text-stone-700">
          {t("profile.fullName")}
          <input
            value={fullName}
            onChange={(e) => setFullName(e.target.value)}
            maxLength={120}
            className="mt-1 w-full rounded-lg border border-stone-300 px-3 py-2 text-sm outline-none focus:border-brand-400 focus:ring-2 focus:ring-brand-100"
          />
        </label>
        <label className="mt-4 block text-sm font-medium text-stone-700">
          {t("profile.displayName")}
          <input
            value={displayName}
            onChange={(e) => setDisplayName(e.target.value)}
            maxLength={40}
            placeholder={user.public_name}
            className="mt-1 w-full rounded-lg border border-stone-300 px-3 py-2 text-sm outline-none focus:border-brand-400 focus:ring-2 focus:ring-brand-100"
          />
          <span className="mt-1 block text-xs font-normal text-stone-500">{t("profile.displayNameHint")}</span>
        </label>

        {error && <p className="mt-4 rounded-lg bg-rose-50 px-3 py-2 text-sm text-rose-700">{error}</p>}

        <div className="mt-6 flex justify-end gap-2">
          <button onClick={onClose} className="rounded-lg border border-stone-300 px-4 py-2 text-sm font-semibold text-stone-700 hover:bg-stone-50">
            {t("profile.cancel")}
          </button>
          <button
            onClick={() => void save()}
            disabled={busy !== null}
            className="flex items-center gap-1.5 rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white disabled:opacity-60"
          >
            {busy === "save" && <Loader2 className="h-4 w-4 animate-spin" />}
            {t("profile.save")}
          </button>
        </div>
      </div>
    </div>
  );
}
