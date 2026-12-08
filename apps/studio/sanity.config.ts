// apps/studio/sanity.config.ts — Studio của LYDATA (architecture.md §12).
import { defineConfig } from "sanity";
import { structureTool } from "sanity/structure";
import { visionTool } from "@sanity/vision";
import { LOCKED_TYPES, schemaTypes } from "./schemaTypes";
import { structure } from "./structure";

export default defineConfig({
  name: "lydata",
  title: "LYDATA – Nội dung",
  projectId: "1tukyhzu",
  dataset: "production",

  plugins: [
    structureTool({ structure }),
    // Vision: chạy thử truy vấn GROQ (cho người kỹ thuật). Người sửa nội dung không cần dùng.
    visionTool({ defaultApiVersion: "2025-01-01" }),
  ],

  schema: {
    types: schemaTypes,
    // Không cho tạo mới: mọi document có ID cố định do script migrate tạo (topic mới vẫn tạo trong Git).
    templates: (prev) => prev.filter((t) => !LOCKED_TYPES.has(t.schemaType)),
  },

  document: {
    // Ẩn nút "+ Create" ở thanh trên.
    newDocumentOptions: (prev) => prev.filter((item) => !LOCKED_TYPES.has(item.templateId)),
    // Chỉ còn Publish / Discard changes / Unpublish... : bỏ Delete và Duplicate (bản nhân bản có ID không private).
    actions: (prev, ctx) =>
      LOCKED_TYPES.has(ctx.schemaType) ? prev.filter((a) => a.action !== "delete" && a.action !== "duplicate") : prev,
  },
});
