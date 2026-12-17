// apps/studio/structure.ts — sidebar tiếng Việt, sắp theo cách tìm nội dung trên web:
//   Lý thuyết & Quiz → khóa (theo lộ trình) → chủ đề (đánh số) → bài lý thuyết + các quiz của chủ đề đó
//   Thông tin khóa học → 13 khóa (theo lộ trình)
//   Chữ giao diện → trang → mục (đặt tên theo vị trí trên trang)
import type { StructureResolver } from "sanity/structure";
import { COURSES, UI_PAGES } from "./courses";

const API_VERSION = "2025-01-01";

export const structure: StructureResolver = (S) =>
  S.list()
    .title("Nội dung LYDATA")
    .items([
      S.listItem()
        .title("📚 Lý thuyết & Quiz")
        .id("learning")
        .child(
          S.list()
            .title("Chọn khóa")
            .items(
              COURSES.map((c) =>
                S.listItem()
                  .title(c.title)
                  .id(`learning-${c.key}`)
                  .child(
                    S.documentList()
                      .title(c.title)
                      .apiVersion(API_VERSION)
                      .schemaType("topicContent")
                      .filter('_type == "topicContent" && course == $course')
                      .params({ course: c.key })
                      .defaultOrdering([{ field: "order", direction: "asc" }])
                      .initialValueTemplates([])
                      // Bấm một chủ đề ⇒ cột kế tiếp: bài lý thuyết (đầu tiên) + các quiz của chủ đề, theo thứ tự.
                      .child((topicId: string) =>
                        S.documentList()
                          .title("Lý thuyết & quiz của chủ đề")
                          .apiVersion(API_VERSION)
                          .filter('_id == $topicId || (_type == "quiz" && topic._ref == $topicId)')
                          .params({ topicId })
                          .defaultOrdering([
                            { field: "_type", direction: "desc" }, // topicContent trước quiz
                            { field: "order", direction: "asc" },
                          ])
                          .initialValueTemplates([])
                          // Danh sách trộn 2 loại: phải nói rõ loại khi mở, nếu không Studio mở bài lý thuyết
                          // bằng khuôn của quiz ("Unknown fields found"). ID cố định nên suy ra loại từ ID.
                          .child((docId: string) =>
                            S.document()
                              .documentId(docId)
                              .schemaType(docId.replace(/^drafts\./, "").startsWith("private.topic.") ? "topicContent" : "quiz"),
                          ),
                      ),
                  ),
              ),
            ),
        ),
      S.listItem()
        .title("🎓 Thông tin khóa học")
        .id("courses")
        .child(
          S.list()
            .title("Khóa học")
            .items(
              COURSES.map((c) =>
                S.listItem()
                  .title(c.title)
                  .id(`course-${c.key}`)
                  .child(S.document().schemaType("course").documentId(`course-${c.key}`).title(c.title)),
              ),
            ),
        ),
      S.divider(),
      S.listItem()
        .title("🖥️ Chữ giao diện")
        .id("ui")
        .child(
          S.list()
            .title("Chọn trang")
            .items(
              UI_PAGES.map((p) =>
                S.listItem()
                  .title(p.title)
                  .id(`ui-${p.key}`)
                  .child(
                    S.documentList()
                      .title(p.title)
                      .apiVersion(API_VERSION)
                      .schemaType("uiSection")
                      .filter('_type == "uiSection" && page == $page')
                      .params({ page: p.key })
                      .defaultOrdering([{ field: "order", direction: "asc" }])
                      .initialValueTemplates([]),
                  ),
              ),
            ),
        ),
    ]);
