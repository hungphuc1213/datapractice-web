// apps/studio/structure.ts — sidebar tiếng Việt cho người không rành code.
import type { StructureResolver } from "sanity/structure";
import { COURSES, UI_PAGES } from "./courses";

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
                    S.list()
                      .title(c.title)
                      .items([
                        S.listItem()
                          .title("Chủ đề & lý thuyết")
                          .id(`topics-${c.key}`)
                          .child(
                            S.documentList()
                              .title("Chủ đề")
                              .apiVersion("2025-01-01")
                              .schemaType("topicContent")
                              .filter('_type == "topicContent" && course == $course')
                              .params({ course: c.key })
                              .defaultOrdering([{ field: "order", direction: "asc" }])
                              .initialValueTemplates([]),
                          ),
                        S.listItem()
                          .title("Quiz")
                          .id(`quizzes-${c.key}`)
                          .child(
                            S.documentList()
                              .title("Quiz")
                              .apiVersion("2025-01-01")
                              .schemaType("quiz")
                              .filter('_type == "quiz" && course == $course')
                              .params({ course: c.key })
                              .defaultOrdering([
                                { field: "order", direction: "asc" },
                                { field: "slug", direction: "asc" },
                              ])
                              .initialValueTemplates([]),
                          ),
                      ]),
                  ),
              ),
            ),
        ),
      S.listItem()
        .title("🎓 Thông tin khóa học")
        .id("courses")
        .child(
          S.documentList()
            .title("Khóa học")
            .apiVersion("2025-01-01")
            .schemaType("course")
            .filter('_type == "course"')
            .initialValueTemplates([]),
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
                  .child(S.document().schemaType("uiPage").documentId(`ui-${p.key}`).title(p.title)),
              ),
            ),
        ),
    ]);
