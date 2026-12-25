// apps/studio/schemaTypes/quiz.ts — quiz của một chủ đề (problems/<topic>/quizzes/<slug>.yaml).
// ID: private.quiz.<slug>. Đáp án chỉ API đọc được (bằng token), không bao giờ gửi xuống trình duyệt.
import { defineArrayMember, defineField, defineType } from "sanity";

const LETTERS = "ABCDEF";

const imageFields = [
  defineField({
    name: "image",
    title: "Hình của câu hỏi (đường dẫn trên web)",
    type: "string",
    description: "Ví dụ /pbi/model.webp. File nằm trong apps/web/public.",
    validation: (r) => r.regex(/^\/[a-z0-9/_.-]+\.(webp|png|svg)$/, { name: "đường dẫn hình" }),
  }),
  defineField({ name: "imageAltVi", title: "Mô tả hình (tiếng Việt)", type: "string" }),
  defineField({ name: "imageAlt", title: "Mô tả hình (English)", type: "string" }),
];

export const quizOption = defineType({
  name: "quizOption",
  title: "Lựa chọn",
  type: "object",
  fields: [
    defineField({ name: "textVi", title: "Nội dung (tiếng Việt)", type: "text", rows: 2 }),
    defineField({ name: "text", title: "Nội dung (English)", type: "text", rows: 2, validation: (r) => r.required() }),
    defineField({
      name: "isCorrect",
      title: "Đây là đáp án đúng",
      type: "boolean",
      initialValue: false,
    }),
  ],
  preview: {
    select: { textVi: "textVi", text: "text", isCorrect: "isCorrect" },
    prepare: ({ textVi, text, isCorrect }) => ({
      title: `${isCorrect ? "✅ " : ""}${textVi || text || "(trống)"}`,
      subtitle: textVi ? text : undefined,
    }),
  },
});

export const choiceQuestion = defineType({
  name: "choiceQuestion",
  title: "Câu trắc nghiệm",
  type: "object",
  fields: [
    defineField({ name: "promptVi", title: "Câu hỏi (tiếng Việt)", type: "text", rows: 3 }),
    defineField({ name: "prompt", title: "Câu hỏi (English)", type: "text", rows: 3, validation: (r) => r.required() }),
    ...imageFields,
    defineField({
      name: "options",
      title: "Các lựa chọn",
      type: "array",
      of: [defineArrayMember({ type: "quizOption" })],
      description: "2 đến 6 lựa chọn. Tick đúng 1 lựa chọn là đáp án. Web tự xáo thứ tự khi hiện cho học viên.",
      validation: (r) =>
        r
          .required()
          .min(2)
          .max(6)
          .custom((opts?: { isCorrect?: boolean; textVi?: string }[]) => {
            if (!opts) return true;
            const correct = opts.filter((o) => o.isCorrect).length;
            if (correct !== 1) return `Phải có đúng 1 đáp án đúng (đang có ${correct})`;
            const texts = (opts as { text?: string }[]).map((o) => (o.text ?? "").trim());
            if (new Set(texts).size !== texts.length) return "Các lựa chọn (English) không được trùng nhau";
            const withVi = opts.filter((o) => (o.textVi ?? "").trim()).length;
            if (withVi > 0 && withVi < opts.length) return "Đã dịch thì phải dịch đủ mọi lựa chọn (hoặc để trống hết)";
            return true;
          }),
    }),
    defineField({ name: "explanationVi", title: "Giải thích (tiếng Việt)", type: "text", rows: 3 }),
    defineField({ name: "explanation", title: "Giải thích (English)", type: "text", rows: 3, validation: (r) => r.required() }),
  ],
  preview: {
    select: { promptVi: "promptVi", prompt: "prompt", options: "options" },
    prepare: ({ promptVi, prompt, options }) => {
      const list = (options ?? []) as { isCorrect?: boolean }[];
      const idx = list.findIndex((o) => o.isCorrect);
      return {
        title: promptVi || prompt || "(câu hỏi trống)",
        subtitle: `Trắc nghiệm · ${list.length} lựa chọn · đáp án ${idx >= 0 ? LETTERS[idx] : "?"}`,
      };
    },
  },
});

export const orderQuestion = defineType({
  name: "orderQuestion",
  title: "Câu sắp xếp (kéo thả)",
  type: "object",
  fields: [
    defineField({ name: "promptVi", title: "Câu hỏi (tiếng Việt)", type: "text", rows: 3 }),
    defineField({ name: "prompt", title: "Câu hỏi (English)", type: "text", rows: 3, validation: (r) => r.required() }),
    ...imageFields,
    defineField({
      name: "items",
      title: "Các bước, theo THỨ TỰ ĐÚNG (English)",
      type: "array",
      of: [defineArrayMember({ type: "string" })],
      description:
        "Nhập đúng thứ tự, 3 đến 12 dòng, không trùng nhau. Web tự xáo khi hiện. " +
        "Câu code: thụt lề bằng 4 dấu cách mỗi cấp (4, 8, 12...).",
      validation: (r) =>
        r
          .required()
          .min(3)
          .max(12)
          .custom((items: string[] | undefined, ctx) => {
            if (!items) return true;
            if (new Set(items.map((i) => i.trim())).size !== items.length) return "Các dòng không được trùng nhau";
            const code = (ctx.parent as { code?: boolean } | undefined)?.code;
            if (code) {
              const bad = items.filter((i) => (i.length - i.trimStart().length) % 4 !== 0);
              if (bad.length) return `Thụt lề phải là bội số của 4 dấu cách: ${bad.map((b) => JSON.stringify(b)).join(", ")}`;
            }
            return true;
          }),
    }),
    defineField({
      name: "itemsVi",
      title: "Các bước, theo thứ tự đúng (tiếng Việt, không bắt buộc)",
      type: "array",
      of: [defineArrayMember({ type: "string" })],
      validation: (r) =>
        r.custom((vi: string[] | undefined, ctx) => {
          const en = (ctx.parent as { items?: string[] } | undefined)?.items ?? [];
          if (vi && vi.length && vi.length !== en.length) return `Bản tiếng Việt phải có ${en.length} dòng như bản tiếng Anh`;
          return true;
        }),
    }),
    defineField({
      name: "code",
      title: "Đây là câu sắp xếp code (có thụt lề)",
      type: "boolean",
      initialValue: false,
    }),
    defineField({ name: "explanationVi", title: "Giải thích (tiếng Việt)", type: "text", rows: 3 }),
    defineField({ name: "explanation", title: "Giải thích (English)", type: "text", rows: 3, validation: (r) => r.required() }),
  ],
  preview: {
    select: { promptVi: "promptVi", prompt: "prompt", items: "items", code: "code" },
    prepare: ({ promptVi, prompt, items, code }) => ({
      title: promptVi || prompt || "(câu hỏi trống)",
      subtitle: `Sắp xếp${code ? " code" : ""} · ${(items ?? []).length} dòng`,
    }),
  },
});

export const quiz = defineType({
  name: "quiz",
  title: "Quiz",
  type: "document",
  fields: [
    defineField({ name: "slug", title: "Mã quiz", type: "string", readOnly: true, validation: (r) => r.required() }),
    defineField({ name: "course", title: "Khóa", type: "string", readOnly: true, hidden: true }),
    defineField({ name: "order", title: "Thứ tự", type: "number", readOnly: true, hidden: true }),
    defineField({
      name: "topic",
      title: "Thuộc chủ đề",
      type: "reference",
      to: [{ type: "topicContent" }],
      readOnly: true,
      validation: (r) => r.required(),
    }),
    defineField({ name: "titleVi", title: "Tên quiz (tiếng Việt)", type: "string", validation: (r) => r.max(100) }),
    defineField({ name: "title", title: "Tên quiz (English)", type: "string", validation: (r) => r.required().max(100) }),
    defineField({
      name: "questions",
      title: "Câu hỏi",
      type: "array",
      of: [defineArrayMember({ type: "choiceQuestion" }), defineArrayMember({ type: "orderQuestion" })],
      description: "Tối đa 20 câu. Kéo để đổi thứ tự câu. Điểm cũ của học viên không bị ảnh hưởng khi sửa.",
      validation: (r) => r.required().min(1).max(20),
    }),
  ],
  orderings: [{ title: "Thứ tự", name: "order", by: [{ field: "order", direction: "asc" }] }],
  preview: {
    select: { titleVi: "titleVi", title: "title", slug: "slug", questions: "questions", order: "order" },
    prepare: ({ titleVi, title, slug, questions, order }) => ({
      title: `📝 Quiz ${typeof order === "number" ? order + 1 : ""}: ${titleVi || title || slug}`,
      subtitle: `${(questions ?? []).length} câu hỏi`,
    }),
  },
});
