// apps/studio/schemaTypes/uiPage.ts — chữ giao diện của một trang (ID ui-<page>).
// Mỗi dòng ứng với 1 key trong apps/web/src/lib/i18n*.ts. Không thêm/xóa được dòng (key phải có trong code);
// ô trống ⇒ web dùng chữ mặc định trong code.
import { defineArrayMember, defineField, defineType } from "sanity";
import { placeholderError } from "./shared";

export const uiString = defineType({
  name: "uiString",
  title: "Dòng chữ",
  type: "object",
  fields: [
    defineField({ name: "key", title: "Mã (key)", type: "string", readOnly: true }),
    defineField({ name: "where", title: "Vị trí trên trang", type: "string", readOnly: true }),
    defineField({ name: "placeholders", title: "Biến bắt buộc", type: "array", of: [{ type: "string" }], readOnly: true, hidden: true }),
    defineField({
      name: "vi",
      title: "Tiếng Việt",
      type: "text",
      rows: 2,
      validation: (r) =>
        r.custom((v: string | undefined, ctx) => placeholderError(v, (ctx.parent as { placeholders?: string[] })?.placeholders) ?? true),
    }),
    defineField({
      name: "en",
      title: "English",
      type: "text",
      rows: 2,
      validation: (r) =>
        r.custom((v: string | undefined, ctx) => placeholderError(v, (ctx.parent as { placeholders?: string[] })?.placeholders) ?? true),
    }),
  ],
  preview: {
    select: { vi: "vi", en: "en", key: "key", where: "where" },
    prepare: ({ vi, en, key, where }) => ({ title: vi || en || "(trống: dùng chữ mặc định)", subtitle: where || key }),
  },
});

export const faqItem = defineType({
  name: "faqItem",
  title: "Câu hỏi thường gặp",
  type: "object",
  fields: [
    defineField({ name: "questionVi", title: "Câu hỏi (tiếng Việt)", type: "string", validation: (r) => r.required() }),
    defineField({ name: "answerVi", title: "Trả lời (tiếng Việt)", type: "text", rows: 4, validation: (r) => r.required() }),
    defineField({ name: "question", title: "Question (English)", type: "string", validation: (r) => r.required() }),
    defineField({ name: "answer", title: "Answer (English)", type: "text", rows: 4, validation: (r) => r.required() }),
  ],
  preview: { select: { title: "questionVi", subtitle: "question" } },
});

export const uiPage = defineType({
  name: "uiPage",
  title: "Chữ giao diện",
  type: "document",
  fields: [
    defineField({ name: "page", title: "Trang", type: "string", readOnly: true }),
    defineField({
      name: "strings",
      title: "Các dòng chữ",
      type: "array",
      of: [defineArrayMember({ type: "uiString" })],
      options: { disableActions: ["add", "addBefore", "addAfter", "duplicate", "remove", "copy"] },
      description: "Chỉ sửa chữ. Giữ nguyên các biến trong ngoặc nhọn như {n}. Xóa hết chữ trong ô ⇒ web dùng chữ mặc định.",
    }),
    defineField({
      name: "faq",
      title: "Câu hỏi thường gặp",
      type: "array",
      of: [defineArrayMember({ type: "faqItem" })],
      hidden: ({ document }) => document?.page !== "pricing",
      description: "Thêm, xóa, kéo để đổi thứ tự. Hiện ở cuối trang Bảng giá.",
    }),
  ],
  preview: { select: { title: "page" }, prepare: ({ title }) => ({ title: `Chữ giao diện: ${title}` }) },
});
