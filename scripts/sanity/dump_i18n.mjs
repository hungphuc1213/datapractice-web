// scripts/sanity/dump_i18n.mjs — in từ điển chữ giao diện EN/VI (apps/web/src/lib/i18n*.ts) ra JSON, cùng thứ tự gộp như i18n.tsx.
// Dùng: node scripts/sanity/dump_i18n.mjs apps/web/src/lib > build/i18n.json
import fs from "node:fs";
const dir = process.argv[2];
function obj(file, name) {
  const src = fs.readFileSync(`${dir}/${file}`, "utf8");
  const start = src.search(new RegExp(`const ${name}\\b[^=]*=\\s*\\{`));
  if (start < 0) throw new Error(`${name} not in ${file}`);
  const open = src.indexOf("{", src.indexOf("=", start));
  // brace matching that skips strings/template literals/comments
  let i = open, depth = 0, q = null;
  for (; i < src.length; i++) {
    const c = src[i], n = src[i + 1];
    if (q) { if (c === "\\") { i++; continue; } if (c === q) q = null; continue; }
    if (c === "/" && n === "/") { i = src.indexOf("\n", i); continue; }
    if (c === "/" && n === "*") { i = src.indexOf("*/", i) + 1; continue; }
    if (c === '"' || c === "'" || c === "`") { q = c; continue; }
    if (c === "{") depth++;
    if (c === "}") { depth--; if (depth === 0) break; }
  }
  return new Function(`return (${src.slice(open, i + 1)})`)();
}
const EN = { ...obj("i18n.tsx", "EN_BASE"), ...obj("i18n-extra.ts", "EN_EXTRA"), ...obj("i18n-learning.ts", "EN_LEARN"), ...obj("i18n-audit.ts", "EN_AUDIT"), ...obj("i18n-review.ts", "EN_REVIEW") };
const VI = { ...obj("i18n.tsx", "VI_BASE"), ...obj("i18n-extra.ts", "VI_EXTRA"), ...obj("i18n-learning.ts", "VI_LEARN"), ...obj("i18n-audit.ts", "VI_AUDIT"), ...obj("i18n-review.ts", "VI_REVIEW") };
process.stdout.write(JSON.stringify({ en: EN, vi: VI }, null, 1));
