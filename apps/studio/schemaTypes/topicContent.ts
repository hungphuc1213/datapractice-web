// apps/studio/schemaTypes/topicContent.ts — tên, mô tả và bài lý thuyết của một chủ đề.
// ID: private.topic.<slug> (có dấu chấm ⇒ không ai đọc được nếu không có token, xem architecture.md §12).
// Chủ đề mới vẫn tạo trong Git (problems/<slug>/topic.yaml); Studio chỉ sửa chữ.
import { defineField, defineType } from "sanity";
import { LANG_GROUPS } from "./shared";

export const topicContent = defineType({
  name: "topicContent",
  title: "Chủ đề & lý thuyết",
  type: "document",
  groups: LANG_GROUPS,
  fields: [
    defineField({
      name: "slug",
      title: "Mã chủ đề",
      type: "string",
      readOnly: true,
      description: "Trùng tên thư mục trong problems/. Không sửa được.",
      validation: (r) => r.required(),
    }),
    defineField({ name: "course", title: "Khóa", type: "string", readOnly: true, hidden: true }),
    defineField({ name: "order", title: "Thứ tự", type: "number", readOnly: true, hidden: true }),

    defineField({
      name: "titleVi",
      title: "Tên chủ đề",
      type: "string",
      group: "vi",
      description: "Hiện trên trang khóa học. Để trống thì web dùng tên tiếng Anh.",
      validation: (r) => r.max(80),
    }),
    defineField({
      name: "descriptionVi",
      title: "Mô tả ngắn",
      type: "text",
      rows: 3,
      group: "vi",
      validation: (r) => r.max(300),
    }),
    defineField({
      name: "lessonMdVi",
      title: "Bài lý thuyết (Markdown)",
      type: "text",
      rows: 30,
      group: "vi",
      description:
        "Viết bằng Markdown: ## tiêu đề, **đậm**, `code`, ```sql ... ``` cho khối code, bảng |a|b|. " +
        "Ảnh dùng đường dẫn có sẵn /lessons/... Để trống thì web hiện bản tiếng Anh.",
    }),

    defineField({
      name: "title",
      title: "Title",
      type: "string",
      group: "en",
      validation: (r) => r.required().max(80),
    }),
    defineField({ name: "description", title: "Description", type: "text", rows: 3, group: "en", validation: (r) => r.max(300) }),
    defineField({
      name: "lessonMd",
      title: "Lesson (Markdown)",
      type: "text",
      rows: 30,
      group: "en",
      description: "Bản gốc tiếng Anh. Chủ đề có quiz/lý thuyết thì không được để trống.",
    }),
  ],
  orderings: [{ title: "Thứ tự trong khóa", name: "order", by: [{ field: "order", direction: "asc" }] }],
  preview: {
    select: { titleVi: "titleVi", title: "title", slug: "slug", lesson: "lessonMd", order: "order" },
    // order: SQL 1-8, Python 101-108, Excel 201-208... ⇒ order % 100 = số thứ tự chủ đề trong khóa.
    prepare: ({ titleVi, title, slug, lesson, order }) => ({
      title: `📖 ${typeof order === "number" ? `${order % 100}. ` : ""}${titleVi || title || slug}`,
      subtitle: lesson ? "Tên chủ đề & bài lý thuyết" : "Tên chủ đề (chưa có lý thuyết)",
    }),
  },
});
