// apps/web/src/lib/headingId.ts
/** Anchor of a lesson heading, the same for the page and its table of contents ("2. Đọc query" -> "2-doc-query"). */
export function headingId(text: string): string {
  return text
    .toLowerCase()
    .replace(/đ/g, "d")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");
}
