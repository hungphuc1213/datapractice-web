// apps/studio/courses.ts — 13 khóa (SQL tách đôi 2026-12-17), cùng key với apps/web/src/lib/courses.ts (topics.course trong DB).
export const COURSES: { key: string; title: string }[] = [
  { key: "foundations", title: "Data Foundations" },
  { key: "excel", title: "Excel for Data Analysis" },
  { key: "sql", title: "SQL Fundamentals" },
  { key: "sqli", title: "Intermediate SQL" },
  { key: "pyb", title: "Python Fundamentals" },
  { key: "pyi", title: "Intermediate Python" },
  { key: "python", title: "Python for Data Analysis" },
  { key: "stats", title: "Statistics for Data Analysis" },
  { key: "git", title: "Git for Data Analysis" },
  { key: "ct", title: "Critical Thinking & Problem Solving" },
  { key: "kpi", title: "KPI Metrics" },
  { key: "viz", title: "Data Visualization" },
  { key: "story", title: "Data Storytelling" },
];

/** Trang có chữ giao diện sửa được; mỗi trang gồm nhiều mục (document uiSection, page = key). */
export const UI_PAGES: { key: string; title: string }[] = [
  { key: "courses", title: "Trang Khóa học" },
  { key: "submissions", title: "Bài nộp" },
  { key: "rankings", title: "Xếp hạng" },
  { key: "discuss", title: "Thảo luận" },
  { key: "pricing", title: "Bảng giá & thanh toán" },
];
