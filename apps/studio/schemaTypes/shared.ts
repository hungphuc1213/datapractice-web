// apps/studio/schemaTypes/shared.ts — nhóm tab và quy tắc dùng chung.

/** Mỗi document chia 2 tab: Tiếng Việt (mở sẵn) và English. */
export const LANG_GROUPS = [
  { name: "vi", title: "Tiếng Việt", default: true },
  { name: "en", title: "English" },
];

/** Tìm các biến dạng {n}, {price} trong một chuỗi. */
export function placeholdersOf(text: string | undefined): string[] {
  return Array.from(new Set((text ?? "").match(/\{[a-zA-Z0-9_]+\}/g) ?? [])).sort();
}

/** Lỗi nếu `text` thiếu hoặc thừa biến so với danh sách gốc; null nếu khớp. */
export function placeholderError(text: string | undefined, expected: string[] | undefined): string | null {
  if (!text) return null;
  const want = [...(expected ?? [])].sort();
  const got = placeholdersOf(text);
  const missing = want.filter((p) => !got.includes(p));
  const extra = got.filter((p) => !want.includes(p));
  if (!missing.length && !extra.length) return null;
  const parts = [];
  if (missing.length) parts.push(`thiếu ${missing.join(", ")}`);
  if (extra.length) parts.push(`thừa ${extra.join(", ")}`);
  return `Biến trong ngoặc nhọn phải giữ nguyên: ${parts.join("; ")}`;
}
