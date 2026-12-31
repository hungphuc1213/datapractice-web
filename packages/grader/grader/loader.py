# packages/grader/grader/loader.py
"""Load and structurally validate topics and problem directories (architecture §3).

Layout:  problems/<topic>/topic.yaml
         problems/<topic>/<type>-<NNN>-<slug>/problem.yaml ...

`load_problem_dir(path)` parses problem.yaml into a ProblemSpec, attaches the parent topic (when the
parent folder has a topic.yaml) and checks the files around it. `discover_topics(root)` returns the
topics in display order with their problem folders. Nothing here reads CSV contents (see
`grader.io`) or executes anything.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import yaml
from pydantic import ValidationError

from grader.spec import SLUG_RE, ProblemSpec, ProblemType, TopicSpec

PROBLEM_FILE = "problem.yaml"
TOPIC_FILE = "topic.yaml"
STATEMENT_FILE = "statement.md"
EDITORIAL_FILE = "editorial.md"  # optional: explained solution shown to learners on request
INSIGHT_FILE = "insight.md"  # optional: business question the learner answers in words after solving
# Vietnamese versions (optional): shown when the learner picks Vietnamese; English is the fallback.
STATEMENT_VI_FILE = "statement.vi.md"
EDITORIAL_VI_FILE = "editorial.vi.md"
INSIGHT_VI_FILE = "insight.vi.md"
DATA_DIR = "data"
WRONG_SOLUTIONS_DIR = "wrong_solutions"

# Per problem type: (starter file, solution file, wrong-solution glob).
_TYPE_FILES: dict[ProblemType, tuple[str, str, str]] = {
    ProblemType.SQL: ("starter.sql", "solution.sql", "*.sql"),
    ProblemType.PYTHON: ("starter.py", "solution.py", "*.py"),
    ProblemType.EXCEL: ("template.json", "solution_formulas.json", "*.json"),
    ProblemType.GIT: ("starter.sh", "solution.sh", "*.sh"),  # one git command per line
    # Power BI: DAX definitions (mode dax) or Power Query steps as JSON (mode pq).
    ProblemType.PBI: ("starter.txt", "solution.txt", "*.txt"),
}

# Files ignored when hashing a problem directory (OS / tooling junk).
_IGNORED_NAMES = frozenset({".DS_Store", "Thumbs.db", "desktop.ini"})
_IGNORED_DIRS = frozenset({"__pycache__", ".pytest_cache", ".ipynb_checkpoints"})
# Courses whose topics hold only a lesson + quizzes (no graded problems).
THEORY_ONLY_COURSES = frozenset({"foundations", "viz", "ct"})
# Problem types a course may hold (default: the type named like the course).
COURSE_PROBLEM_TYPES: dict[str, frozenset[str]] = {
    "stats": frozenset({"python"}),
    "pyb": frozenset({"python"}),
    "pyi": frozenset({"python"}),
    "sqli": frozenset({"sql"}),
    "kpi": frozenset({"sql"}),
    "story": frozenset({"sql"}),
    "ai": frozenset({"sql"}),
    "pbii": frozenset({"pbi"}),
    # domain knowledge: the tool follows the business task
    "ecom": frozenset({"sql", "python", "excel"}),
    "bank": frozenset({"sql", "python", "excel"}),
    "scm": frozenset({"sql", "python", "excel"}),
    "mkt": frozenset({"sql", "python", "excel"}),
    "hr": frozenset({"sql", "python", "excel"}),
    "mfg": frozenset({"sql", "python", "excel"}),
    "saas": frozenset({"sql", "python", "excel"}),
    "health": frozenset({"sql", "python", "excel"}),
}
# Courses mixing lesson-only topics and topics with problems: a topic without problems needs a lesson + quiz.
MIXED_COURSES = frozenset({"sql", "sqli", "kpi", "story", "git", "pbi", "pbii", "ai", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"})
# Courses whose problems must all be graded as plain functions (checker.function).
FUNCTION_COURSES = frozenset({"pyb", "pyi"})


def course_problem_types(course: str) -> frozenset[str]:
    """Problem types allowed in a topic of `course`."""
    return COURSE_PROBLEM_TYPES.get(course, frozenset({course}))


class ProblemLoadError(Exception):
    """A problem/topic yaml is invalid or the directory layout is malformed. Holds every error found."""

    def __init__(self, problem_dir: Path, errors: list[str]) -> None:
        self.problem_dir = problem_dir
        self.errors = errors
        joined = "\n  - ".join(errors)
        super().__init__(f"{problem_dir.name}:\n  - {joined}")


@dataclass(frozen=True)
class ProblemDir:
    """A loaded problem: the validated spec plus the paths of its files."""

    root: Path
    spec: ProblemSpec
    statement_path: Path
    starter_path: Path
    solution_path: Path
    wrong_solution_paths: tuple[Path, ...]
    topic: TopicSpec | None = None  # None only for a problem folder outside problems/<topic>/

    @property
    def slug(self) -> str:
        return self.spec.slug

    def data_dir(self, test_id: str) -> Path:
        return self.root / DATA_DIR / test_id

    def table_csv(self, test_id: str, table: str) -> Path:
        return self.data_dir(test_id) / f"{table}.csv"

    def read_statement(self) -> str:
        return self.statement_path.read_text(encoding="utf-8")

    def read_starter(self) -> str:
        return self.starter_path.read_text(encoding="utf-8")

    def read_solution(self) -> str:
        return self.solution_path.read_text(encoding="utf-8")

    def read_insight(self) -> str:
        """The "query to insight" question (insight.md), or "" when the problem has none."""
        path = self.root / INSIGHT_FILE
        return path.read_text(encoding="utf-8").strip() if path.is_file() else ""

    def read_editorial(self) -> str:
        """Learner-facing explanation (editorial.md), or "" when the problem has none yet."""
        path = self.root / EDITORIAL_FILE
        return path.read_text(encoding="utf-8") if path.is_file() else ""

    def _read_optional(self, name: str, strip: bool = False) -> str:
        path = self.root / name
        if not path.is_file():
            return ""
        text = path.read_text(encoding="utf-8")
        return text.strip() if strip else text

    def read_statement_vi(self) -> str:
        return self._read_optional(STATEMENT_VI_FILE)

    def read_editorial_vi(self) -> str:
        return self._read_optional(EDITORIAL_VI_FILE)

    def read_insight_vi(self) -> str:
        return self._read_optional(INSIGHT_VI_FILE, strip=True)


@dataclass(frozen=True)
class TopicDir:
    """A loaded topic folder: its spec plus the problem folders it contains (sorted by slug)."""

    root: Path
    spec: TopicSpec
    problem_dirs: tuple[Path, ...]

    @property
    def slug(self) -> str:
        return self.spec.slug


def _format_validation_error(exc: ValidationError, file_name: str = PROBLEM_FILE) -> list[str]:
    messages: list[str] = []
    for err in exc.errors():
        loc = ".".join(str(p) for p in err.get("loc", ())) or "<root>"
        messages.append(f"{file_name}: {loc}: {err.get('msg', 'invalid value')}")
    return messages


def parse_problem_yaml(path: Path) -> ProblemSpec:
    """Parse and validate a problem.yaml file. Raises ProblemLoadError."""
    problem_dir = path.parent
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ProblemLoadError(problem_dir, [f"missing {PROBLEM_FILE}"]) from None
    except yaml.YAMLError as exc:
        raise ProblemLoadError(problem_dir, [f"problem.yaml: invalid YAML: {exc}"]) from exc
    if not isinstance(raw, dict):
        raise ProblemLoadError(problem_dir, ["problem.yaml: top level must be a mapping"])
    try:
        return ProblemSpec.model_validate(raw)
    except ValidationError as exc:
        raise ProblemLoadError(problem_dir, _format_validation_error(exc)) from exc


def parse_topic_yaml(path: Path) -> TopicSpec:
    """Parse and validate a topic.yaml file (slug must equal its folder name). Raises ProblemLoadError."""
    topic_dir = path.parent
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ProblemLoadError(topic_dir, [f"missing {TOPIC_FILE}"]) from None
    except yaml.YAMLError as exc:
        raise ProblemLoadError(topic_dir, [f"{TOPIC_FILE}: invalid YAML: {exc}"]) from exc
    if not isinstance(raw, dict):
        raise ProblemLoadError(topic_dir, [f"{TOPIC_FILE}: top level must be a mapping"])
    try:
        spec = TopicSpec.model_validate(raw)
    except ValidationError as exc:
        raise ProblemLoadError(topic_dir, _format_validation_error(exc, TOPIC_FILE)) from exc
    if spec.slug != topic_dir.name:
        raise ProblemLoadError(
            topic_dir, [f"topic slug {spec.slug!r} must equal the directory name {topic_dir.name!r}"]
        )
    return spec


def load_problem_dir(path: str | Path) -> ProblemDir:
    """Load a problem directory and check its structure. Raises ProblemLoadError."""
    root = Path(path).resolve()
    if not root.is_dir():
        raise ProblemLoadError(root, ["not a directory"])
    spec = parse_problem_yaml(root / PROBLEM_FILE)

    errors: list[str] = []
    topic: TopicSpec | None = None
    if (root.parent / TOPIC_FILE).is_file():
        try:
            topic = parse_topic_yaml(root.parent / TOPIC_FILE)
        except ProblemLoadError as exc:
            errors.extend(f"topic {root.parent.name}: {e}" for e in exc.errors)
    if spec.slug != root.name:
        errors.append(f"slug {spec.slug!r} must equal the directory name {root.name!r}")

    statement = root / STATEMENT_FILE
    if not statement.is_file():
        errors.append(f"missing {STATEMENT_FILE}")

    starter_name, solution_name, wrong_glob = _TYPE_FILES[spec.type]
    starter, solution = root / starter_name, root / solution_name
    if not starter.is_file():
        errors.append(f"missing {starter_name}")
    if not solution.is_file():
        errors.append(f"missing {solution_name}")

    wrong_dir = root / WRONG_SOLUTIONS_DIR
    wrong = tuple(sorted(wrong_dir.glob(wrong_glob))) if wrong_dir.is_dir() else ()

    data_root = root / DATA_DIR
    test_ids = [t.id for t in spec.tests]
    if not data_root.is_dir():
        errors.append(f"missing {DATA_DIR}/ directory")
    else:
        for test_id in test_ids:
            test_dir = data_root / test_id
            if not test_dir.is_dir():
                errors.append(f"missing {DATA_DIR}/{test_id}/ for test {test_id!r}")
                continue
            expected_files = {f"{table}.csv" for table in spec.tables}
            present = {p.name for p in test_dir.iterdir() if p.is_file()}
            for missing in sorted(expected_files - present):
                errors.append(f"{DATA_DIR}/{test_id}/{missing} is missing")
            for extra in sorted(present - expected_files - _IGNORED_NAMES):
                errors.append(f"{DATA_DIR}/{test_id}/{extra} is not a declared table")
        for child in sorted(data_root.iterdir()):
            if child.is_dir() and child.name not in test_ids and child.name not in _IGNORED_DIRS:
                errors.append(f"{DATA_DIR}/{child.name}/ is not declared in tests")

    if statement.is_file():
        errors.extend(_focus_errors(spec, root, statement, wrong))

    if spec.type is ProblemType.EXCEL and starter.is_file() and solution.is_file():
        errors.extend(_excel_errors(spec, starter, solution, wrong, root))

    if errors:
        raise ProblemLoadError(root, errors)
    return ProblemDir(
        root=root,
        spec=spec,
        statement_path=statement,
        starter_path=starter,
        solution_path=solution,
        wrong_solution_paths=wrong,
        topic=topic,
    )


def _focus_errors(spec: ProblemSpec, root: Path, statement: Path, wrong: tuple[Path, ...]) -> list[str]:
    """tests[].focus points at an existing Requirements bullet (EN and VI); tests[].traps are wrong solutions."""
    from grader.testcases import requirement_bullets

    errors: list[str] = []
    names = {p.stem for p in wrong}
    n_en = len(requirement_bullets(statement.read_text(encoding="utf-8"), "en"))
    vi_path = root / STATEMENT_VI_FILE
    n_vi = len(requirement_bullets(vi_path.read_text(encoding="utf-8"), "vi")) if vi_path.is_file() else n_en
    for t in spec.tests:
        if t.focus is not None and t.focus > min(n_en, n_vi):
            errors.append(f"test {t.id!r}: focus {t.focus} but the statement has {n_en} (EN) / {n_vi} (VI) bullets")
        for trap in t.traps:
            if trap not in names:
                errors.append(f"test {t.id!r}: trap {trap!r} is not in wrong_solutions/")
    return errors


def _excel_errors(
    spec: ProblemSpec, template_path: Path, solution: Path, wrong: tuple[Path, ...], root: Path
) -> list[str]:
    """template.json valid + consistent with checker.target_cells; answers only fill editable cells."""
    from grader.excel.template import parse_formulas, parse_template, template_errors

    try:
        template = parse_template(template_path.read_text(encoding="utf-8"))
    except (ValueError, ValidationError) as exc:
        return [f"template.json: {exc}"]
    errors = [f"template.json: {e}" for e in template_errors(template, list(spec.checker.target_cells))]
    for path in (solution, *wrong):
        try:
            parse_formulas(path.read_text(encoding="utf-8"), template)
        except ValueError as exc:
            errors.append(f"{path.relative_to(root).as_posix()}: {exc}")
    return errors


def _is_problem_dir(path: Path) -> bool:
    return path.is_dir() and (path / PROBLEM_FILE).is_file()


def layout_errors(problems_root: str | Path) -> list[str]:
    """Problems with the problems/<topic>/<problem>/ layout itself (empty list = OK).

    Checks: no problem folder directly under the root (old flat layout), every folder holding
    problems has a valid topic.yaml, topic orders are unique, problem slugs and numbers
    (`sql-001`) are unique across topics, every problem folder is named like a slug.
    """
    root = Path(problems_root)
    errors: list[str] = []
    orders: dict[int, str] = {}
    slugs: dict[str, str] = {}
    numbers: dict[str, str] = {}
    for child in sorted(p for p in root.iterdir() if p.is_dir() and p.name not in _IGNORED_DIRS):
        if _is_problem_dir(child):
            errors.append(
                f"{child.name}/: problem folders must live inside a topic folder (problems/<topic>/{child.name}/)"
            )
            continue
        problem_dirs = [p for p in sorted(child.iterdir()) if _is_problem_dir(p)]
        if not (child / TOPIC_FILE).is_file():
            if problem_dirs:
                errors.append(f"{child.name}/: contains problems but has no {TOPIC_FILE}")
            continue
        try:
            topic = parse_topic_yaml(child / TOPIC_FILE)
        except ProblemLoadError as exc:
            errors.extend(
                f"{child.name}/{e}" if e.startswith(TOPIC_FILE) else f"{child.name}/: {e}" for e in exc.errors
            )
            continue
        if topic.order in orders:
            errors.append(
                f"{child.name}/{TOPIC_FILE}: order {topic.order} is already used by topic {orders[topic.order]!r}"
            )
        orders[topic.order] = topic.slug
        if topic.course in THEORY_ONLY_COURSES:
            if problem_dirs:
                errors.append(
                    f"{child.name}/: a {topic.course} topic is theory-only (lesson + quizzes), remove the problems"
                )
            if not (child / "lesson.md").is_file():
                errors.append(f"{child.name}/: a {topic.course} topic needs lesson.md")
            if not any((child / "quizzes").glob("*.yaml")):
                errors.append(f"{child.name}/: a {topic.course} topic needs at least one quiz in quizzes/")
            continue
        if not problem_dirs:
            if topic.course in MIXED_COURSES:
                if not (child / "lesson.md").is_file() or not any((child / "quizzes").glob("*.yaml")):
                    errors.append(f"{child.name}/: a {topic.course} topic without problems needs lesson.md and a quiz")
                continue
            errors.append(f"{child.name}/: topic has no problems yet")
        for problem in problem_dirs:
            rel = f"{child.name}/{problem.name}"
            if not SLUG_RE.match(problem.name):
                errors.append(f"{rel}/: folder name is not a problem slug (<type>-<NNN>-<kebab-slug>)")
                continue
            if problem.name.split("-")[0] not in course_problem_types(topic.course):
                errors.append(f"{rel}/: a {problem.name.split('-')[0]} problem cannot live in a {topic.course} course topic")
            if topic.course in FUNCTION_COURSES:
                try:
                    if parse_problem_yaml(problem / PROBLEM_FILE).checker.function is None:
                        errors.append(f"{rel}/: problems of the {topic.course} course need checker.function")
                except ProblemLoadError:
                    pass  # reported by validate_problems with the full message
            if problem.name in slugs:
                errors.append(f"{rel}/: slug already used in {slugs[problem.name]}/")
            slugs[problem.name] = rel
            number = "-".join(problem.name.split("-")[:2])  # e.g. sql-001
            if number in numbers and numbers[number] != rel:
                errors.append(f"{rel}/: number {number} already used by {numbers[number]}/")
            numbers.setdefault(number, rel)
    return errors


def discover_topics(problems_root: str | Path) -> list[TopicDir]:
    """Topics under `problems_root` in display order (topic.yaml `order`, then slug).

    Folders without a topic.yaml and topics whose yaml is invalid are skipped here; call
    `layout_errors()` to report them.
    """
    root = Path(problems_root)
    topics: list[TopicDir] = []
    for child in sorted(p for p in root.iterdir() if p.is_dir() and (p / TOPIC_FILE).is_file()):
        try:
            spec = parse_topic_yaml(child / TOPIC_FILE)
        except ProblemLoadError:
            continue
        problems = tuple(p for p in sorted(child.iterdir()) if _is_problem_dir(p))
        topics.append(TopicDir(root=child.resolve(), spec=spec, problem_dirs=problems))
    topics.sort(key=lambda t: (t.spec.order, t.spec.slug))
    return topics


def discover_problem_dirs(problems_root: str | Path) -> list[Path]:
    """Every problem folder under problems/<topic>/, in display order (topic order, then slug)."""
    return [p for topic in discover_topics(problems_root) for p in topic.problem_dirs]


def _iter_problem_files(root: Path) -> Iterator[Path]:
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if path.name in _IGNORED_NAMES or any(part in _IGNORED_DIRS for part in rel.parts):
            continue
        yield path


def problem_version(problem_dir: str | Path) -> str:
    """Content hash of a problem directory: first 12 hex chars of sha256 (architecture §4.1).

    Hash input = for every file, sorted by relative POSIX path: path bytes, NUL, content, NUL.
    Using POSIX paths and raw bytes keeps the version identical on Windows and Linux (as long as
    git does not rewrite line endings; see .gitattributes recommendation in README).
    """
    root = Path(problem_dir)
    files = list(_iter_problem_files(root))
    files.sort(key=lambda p: p.relative_to(root).as_posix())
    digest = hashlib.sha256()
    for path in files:
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()[:12]
