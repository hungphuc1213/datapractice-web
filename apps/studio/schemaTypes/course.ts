// apps/studio/schemaTypes/course.ts — chữ giới thiệu của một khóa (thay key course.<key>.* trong lib/i18n-extra.ts).
// ID: course-<key>. Slug URL, thứ tự lộ trình, icon vẫn nằm trong code (apps/web/src/lib/courses.ts).
import { defineArrayMember, defineField, defineType } from "sanity";
import { LANG_GROUPS } from "./shared";

export const course = defineType({
  name: "course",
  title: "Khóa học",
  type: "document",
  groups: LANG_GROUPS,
  fields: [
    defineField({ name: "key", title: "Mã khóa", type: "string", readOnly: true, validation: (r) => r.required() }),

    defineField({ name: "titleVi", title: "Tên khóa", type: "string", group: "vi", validation: (r) => r.max(80) }),
    defineField({ name: "taglineVi", title: "Câu giới thiệu ngắn", type: "string", group: "vi", validation: (r) => r.max(120) }),
    defineField({ name: "descriptionVi", title: "Mô tả", type: "text", rows: 4, group: "vi", validation: (r) => r.max(600) }),
    defineField({
      name: "shortVi",
      title: "Tên rút gọn",
      type: "string",
      group: "vi",
      description: "Dùng ở chỗ chật (thẻ, breadcrumb). Ví dụ: SQL",
      validation: (r) => r.max(30),
    }),
    defineField({
      name: "skillsVi",
      title: "Kỹ năng học được",
      type: "array",
      of: [defineArrayMember({ type: "string" })],
      group: "vi",
      description: "Mỗi dòng một kỹ năng, hiện thành các nhãn trên thẻ khóa.",
    }),

    defineField({ name: "title", title: "Title", type: "string", group: "en", validation: (r) => r.required().max(80) }),
    defineField({ name: "tagline", title: "Tagline", type: "string", group: "en", validation: (r) => r.max(120) }),
    defineField({ name: "description", title: "Description", type: "text", rows: 4, group: "en", validation: (r) => r.max(600) }),
    defineField({ name: "short", title: "Short name", type: "string", group: "en", validation: (r) => r.max(30) }),
    defineField({ name: "skills", title: "Skills", type: "array", of: [defineArrayMember({ type: "string" })], group: "en" }),
  ],
  preview: {
    select: { titleVi: "titleVi", title: "title", key: "key" },
    prepare: ({ titleVi, title, key }) => ({ title: titleVi || title || key, subtitle: key }),
  },
});
