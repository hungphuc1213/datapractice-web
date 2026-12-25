// apps/web/src/lib/highlight.ts
// Tiny regex syntax highlighter for the code blocks of lessons, statements and editorials (SQL, Python, bash).
// No dependency: the tokens map to CSS classes `tok-*` defined in globals.css, with the same palette as the
// Monaco theme in components/editor/CodeEditor.tsx (UI review 2026-12-08), so a query looks the same in a lesson
// and in the editor.

export type TokenKind = "comment" | "string" | "number" | "keyword" | "function" | "type" | "constant" | "operator" | "plain";
export interface Token {
  kind: TokenKind;
  text: string;
}

const SQL_KEYWORDS = new Set(
  (
    "select from where and or not in is null as on join inner left right full outer cross natural using group by order having limit offset " +
    "distinct all union intersect except with recursive case when then else end between like ilike exists any some asc desc nulls first last " +
    "insert into values update set delete create table view drop alter add primary key foreign references index if over partition rows range " +
    "unbounded preceding following current row filter within lateral fetch next only true false interval cast"
  ).split(" "),
);
const SQL_TYPES = new Set("int integer bigint smallint numeric decimal real float double precision text varchar char date timestamp time boolean".split(" "));

const PY_KEYWORDS = new Set(
  (
    "and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or " +
    "pass raise return try while with yield match case"
  ).split(" "),
);
const PY_CONSTANTS = new Set(["True", "False", "None"]);
const PY_BUILTINS = new Set(
  "print len range sum min max abs round sorted list dict set tuple str int float bool type isinstance enumerate zip map filter any all open".split(" "),
);

const BASH_KEYWORDS = new Set("git cd ls cat echo mkdir rm mv cp touch pwd python pip".split(" "));

type Rule = [RegExp, TokenKind | ((m: string, next: string) => TokenKind)];

function rulesFor(lang: string): Rule[] | null {
  const word = (kw: Set<string>, types: Set<string>, ci: boolean) => (m: string, next: string): TokenKind => {
    const w = ci ? m.toLowerCase() : m;
    if (kw.has(w)) return "keyword";
    if (types.has(w)) return "type";
    return /^\s*\(/.test(next) ? "function" : "plain";
  };
  switch (lang) {
    case "sql":
      return [
        [/^--[^\n]*/, "comment"],
        [/^\/\*[\s\S]*?\*\//, "comment"],
        [/^'(?:[^']|'')*'/, "string"],
        [/^"(?:[^"])*"/, "plain"], // quoted identifier
        [/^\d+(?:\.\d+)?/, "number"],
        [/^[A-Za-z_][A-Za-z0-9_]*/, word(SQL_KEYWORDS, SQL_TYPES, true)],
        [/^(?:::|<=|>=|<>|!=|\|\||[=<>+\-*/%])/, "operator"],
      ];
    case "python":
    case "py":
      return [
        [/^#[^\n]*/, "comment"],
        [/^[rbfuRBFU]{0,2}("""[\s\S]*?"""|'''[\s\S]*?''')/, "string"],
        [/^[rbfuRBFU]{0,2}("(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')/, "string"],
        [/^\d+(?:\.\d+)?(?:e[+-]?\d+)?/, "number"],
        [/^@[A-Za-z_][\w.]*/, "function"],
        [
          /^[A-Za-z_][A-Za-z0-9_]*/,
          (m, next) => (PY_CONSTANTS.has(m) ? "constant" : PY_KEYWORDS.has(m) ? "keyword" : PY_BUILTINS.has(m) || /^\s*\(/.test(next) ? "function" : "plain"),
        ],
        [/^(?:==|!=|<=|>=|\*\*|\/\/|[=<>+\-*/%&|~])/, "operator"],
      ];
    case "dax":
      return [
        [/^(?:--|\/\/)[^\n]*/, "comment"],
        [/^"(?:[^"]|"")*"/, "string"],
        [/^(?:'[^']+'|[A-Za-z_]\w*)?\[[^\]]+\]/, "type"], // table[column] or [Measure]
        [/^\d+(?:\.\d+)?/, "number"],
        [/^(?:VAR|RETURN|IN|NOT)\b/, "keyword"],
        [/^[A-Za-z_][A-Za-z0-9_.]*/, (_m, next) => (/^\s*\(/.test(next) ? "function" : "plain")],
        [/^(?:<=|>=|<>|&&|\|\||[=<>+\-*/&])/, "operator"],
      ];
    case "bash":
    case "sh":
    case "shell":
      return [
        [/^#[^\n]*/, "comment"],
        [/^"(?:\\.|[^"\\])*"|^'[^']*'/, "string"],
        [/^--?[A-Za-z][\w-]*/, "constant"],
        [/^[A-Za-z_][\w-]*/, (m) => (BASH_KEYWORDS.has(m) ? "keyword" : "plain")],
        [/^(?:>>|>|\|)/, "operator"],
      ];
    default:
      return null;
  }
}

/** Splits `code` into coloured tokens; null when the language has no rules (plain text is shown). */
export function highlight(code: string, lang: string): Token[] | null {
  const rules = rulesFor(lang.toLowerCase());
  if (!rules) return null;
  const out: Token[] = [];
  let i = 0;
  let plain = "";
  const flush = () => {
    if (plain) out.push({ kind: "plain", text: plain });
    plain = "";
  };
  while (i < code.length) {
    const rest = code.slice(i);
    let matched = false;
    for (const [re, kind] of rules) {
      const m = re.exec(rest);
      if (!m || !m[0]) continue;
      const text = m[0];
      const k = typeof kind === "function" ? kind(text, rest.slice(text.length)) : kind;
      if (k === "plain") plain += text;
      else {
        flush();
        out.push({ kind: k, text });
      }
      i += text.length;
      matched = true;
      break;
    }
    if (!matched) {
      plain += code[i];
      i += 1;
    }
  }
  flush();
  return out;
}
