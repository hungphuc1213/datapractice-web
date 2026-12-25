# packages/grader/tests/test_spec_loader.py
from __future__ import annotations

import shutil
from collections.abc import Callable
from pathlib import Path

import pytest
import yaml

from grader.loader import (
    MIXED_COURSES,
    THEORY_ONLY_COURSES,
    ProblemLoadError,
    course_problem_types,
    discover_problem_dirs,
    discover_topics,
    layout_errors,
    load_problem_dir,
    problem_version,
)
from grader.spec import CheckerConfig, ProblemSpec, ProblemType, TopicSpec, canonical_type

from .conftest import PROBLEMS_DIR, PY_PROBLEM_YAML, problem_params


def _base(**overrides: object) -> dict[str, object]:
    data: dict[str, object] = yaml.safe_load(PY_PROBLEM_YAML.format(slug="python-001-sales-by-region"))
    data.update(overrides)
    return data


# ---------------------------------------------------------------- spec


def test_valid_spec_parses_and_canonicalizes_types() -> None:
    spec = ProblemSpec.model_validate(_base(tables={"t": {"a": "int", "b": "text", "c": "decimal(10, 2)"}}))
    assert spec.type is ProblemType.PYTHON
    assert spec.tables == {"t": {"a": "INTEGER", "b": "TEXT", "c": "NUMERIC(10,2)"}}
    assert spec.visible_test.id == "visible"


def test_yaml_float_tolerance_string_is_coerced() -> None:
    # PyYAML (YAML 1.1) parses `1e-6` as the string "1e-6".
    assert yaml.safe_load("x: 1e-6")["x"] == "1e-6"
    assert CheckerConfig.model_validate({"float_tolerance": "1e-6"}).float_tolerance == pytest.approx(1e-6)


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"tests": [{"id": "hidden_1", "hidden": True, "weight": 1}]}, "first test must be 'visible'"),
        (
            {"tests": [{"id": "visible", "hidden": False}, {"id": "sample_2", "hidden": False}]},
            "at least one test must be hidden",
        ),
        ({"tests": [{"id": "sample", "hidden": False}, {"id": "hidden_1", "hidden": True}]}, "first test must be 'visible'"),
        ({"tests": [{"id": "hidden_1", "hidden": True}, {"id": "visible", "hidden": False}]}, "first test must be 'visible'"),
        (
            {"tests": [{"id": "visible", "hidden": False}, {"id": "hidden_1", "hidden": True}, {"id": "sample_2", "hidden": False}]},
            "listed before hidden",
        ),
        ({"tests": [{"id": "visible", "hidden": False}, {"id": "visible", "hidden": True}]}, "duplicate test ids"),
        ({"tests": [{"id": "visible", "hidden": False, "weight": 0}]}, "greater than 0"),
        ({"slug": "Sales By Region"}, "invalid slug"),
        ({"slug": "sql-001-sales-by-region"}, "must start with 'python-'"),
        ({"difficulty": "extreme"}, "difficulty"),
        ({"tables": {"t": {"a": "GEOMETRY"}}}, "unsupported column type"),
        ({"tables": {"T-1": {"a": "INTEGER"}}}, "invalid table name"),
        ({"tables": {}}, "at least one table"),
        ({"checker": {"order_matter": True}}, "Extra inputs"),
        ({"checker": {"target_cells": ["A1"]}}, "only valid for excel"),
        ({"unknown_field": 1}, "Extra inputs"),
        ({"lesson": "Join"}, "Extra inputs"),  # replaced by the topic folder
    ],
)
def test_invalid_specs_rejected(overrides: dict[str, object], message: str) -> None:
    with pytest.raises(Exception, match=message):
        ProblemSpec.model_validate(_base(**overrides))


def test_sql_requires_postgres_dialect() -> None:
    data = _base(slug="sql-001-x", type="sql")
    with pytest.raises(Exception, match="dialect: postgres"):
        ProblemSpec.model_validate(data)
    data["dialect"] = "duckdb"
    with pytest.raises(Exception, match="dialect"):
        ProblemSpec.model_validate(data)
    data["dialect"] = "postgres"
    assert ProblemSpec.model_validate(data).dialect == "postgres"


def test_canonical_type() -> None:
    assert canonical_type(" bigint ") == "BIGINT"
    assert canonical_type("varchar") == "TEXT"
    assert canonical_type("double") == "DOUBLE PRECISION"
    assert canonical_type("Double  Precision") == "DOUBLE PRECISION"
    assert canonical_type("DECIMAL(38,0)") == "NUMERIC(38,0)"
    assert canonical_type("numeric") == "NUMERIC"
    with pytest.raises(ValueError):
        canonical_type("NUMERIC(2,5)")
    with pytest.raises(ValueError, match="unsupported"):
        canonical_type("HUGEINT")  # DuckDB-only type


# ---------------------------------------------------------------- topics


def _make_topic(root: Path, slug: str, order: int, title: str = "Topic", course: str = "sql") -> Path:
    topic = root / slug
    topic.mkdir(parents=True)
    (topic / "topic.yaml").write_text(
        f'slug: {slug}\ntitle: "{title}"\norder: {order}\ncourse: {course}\n', encoding="utf-8"
    )
    return topic


def test_topic_spec_validation() -> None:
    assert TopicSpec.model_validate({"slug": "intro-to-sql", "title": "Introduction to SQL", "order": 0}).order == 0
    with pytest.raises(Exception, match="invalid topic slug"):
        TopicSpec.model_validate({"slug": "Intro SQL", "title": "x", "order": 1})
    with pytest.raises(Exception, match="Extra inputs"):
        TopicSpec.model_validate({"slug": "a", "title": "x", "order": 1, "lessons": []})


def test_discover_topics_order_and_problem_topic(tmp_path: Path, make_python_problem: Callable[..., Path]) -> None:
    src = make_python_problem()
    second = _make_topic(tmp_path / "problems", "advanced", 2, "Advanced")
    first = _make_topic(tmp_path / "problems", "intro-to-pandas", 1, "Introduction to pandas", course="python")
    shutil.move(str(src), str(first / src.name))
    topics = discover_topics(tmp_path / "problems")
    assert [t.slug for t in topics] == ["intro-to-pandas", "advanced"]
    assert [p.name for p in topics[0].problem_dirs] == [src.name]
    assert topics[1].problem_dirs == ()
    assert discover_problem_dirs(tmp_path / "problems") == [first.resolve() / src.name]
    prob = load_problem_dir(first / src.name)
    assert prob.topic is not None and prob.topic.title == "Introduction to pandas"
    assert layout_errors(tmp_path / "problems") == [
        "advanced/: a sql topic without problems needs lesson.md and a quiz"
    ]
    assert second.is_dir()


def test_layout_errors(tmp_path: Path, make_python_problem: Callable[..., Path]) -> None:
    root = tmp_path / "problems"
    root.mkdir()
    flat = make_python_problem()
    shutil.move(str(flat), str(root / flat.name))  # old flat layout
    no_yaml = root / "no-topic-yaml"
    shutil.copytree(root / flat.name, no_yaml / flat.name)
    bad_slug = _make_topic(root, "wrong-name", 1)
    (bad_slug / "topic.yaml").write_text('slug: other\ntitle: "x"\norder: 1\n', encoding="utf-8")
    dup_a = _make_topic(root, "a-topic", 2)
    dup_b = _make_topic(root, "b-topic", 2)
    shutil.copytree(root / flat.name, dup_a / flat.name)
    shutil.copytree(root / flat.name, dup_b / flat.name)
    errors = "\n".join(layout_errors(root))
    assert "must live inside a topic folder" in errors
    assert "no-topic-yaml/: contains problems but has no topic.yaml" in errors
    assert "must equal the directory name" in errors
    assert "order 2 is already used" in errors
    assert "slug already used" in errors


# ---------------------------------------------------------------- loader


def test_load_valid_python_problem(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    prob = load_problem_dir(root)
    assert prob.slug == root.name
    assert prob.solution_path.name == "solution.py"
    assert [p.name for p in prob.wrong_solution_paths] == ["keeps_null_region.py"]
    assert prob.table_csv("hidden_1", "sales") == root / "data" / "hidden_1" / "sales.csv"


def test_broken_yaml_reports_yaml_error(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    (root / "problem.yaml").write_text("slug: [unclosed\n  title: x", encoding="utf-8")
    with pytest.raises(ProblemLoadError, match="invalid YAML"):
        load_problem_dir(root)


def test_yaml_not_a_mapping(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    (root / "problem.yaml").write_text("- a\n- b\n", encoding="utf-8")
    with pytest.raises(ProblemLoadError, match="top level must be a mapping"):
        load_problem_dir(root)


def test_schema_errors_are_collected_with_location(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    data = yaml.safe_load((root / "problem.yaml").read_text(encoding="utf-8"))
    data["difficulty"] = "nope"
    data["timeout_s"] = -1
    (root / "problem.yaml").write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    with pytest.raises(ProblemLoadError) as info:
        load_problem_dir(root)
    text = "\n".join(info.value.errors)
    assert "difficulty" in text
    assert "timeout_s" in text


def test_slug_must_match_directory(make_python_problem: Callable[..., Path], tmp_path: Path) -> None:
    root = make_python_problem()
    moved = root.rename(tmp_path / "python-002-renamed")
    with pytest.raises(ProblemLoadError, match="must equal the directory name"):
        load_problem_dir(moved)


def test_missing_test_data_dir(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    shutil.rmtree(root / "data" / "hidden_1")
    with pytest.raises(ProblemLoadError, match=r"missing data/hidden_1/"):
        load_problem_dir(root)


def test_missing_table_csv_and_extra_files(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    (root / "data" / "visible" / "sales.csv").rename(root / "data" / "visible" / "sale.csv")
    (root / "data" / "hidden_2").mkdir()
    with pytest.raises(ProblemLoadError) as info:
        load_problem_dir(root)
    text = "\n".join(info.value.errors)
    assert "data/visible/sales.csv is missing" in text
    assert "data/visible/sale.csv is not a declared table" in text
    assert "data/hidden_2/ is not declared in tests" in text


def test_missing_solution_and_statement(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    (root / "solution.py").unlink()
    (root / "statement.md").unlink()
    with pytest.raises(ProblemLoadError) as info:
        load_problem_dir(root)
    assert {"missing solution.py", "missing statement.md"} <= set(info.value.errors)


def test_missing_problem_yaml(tmp_path: Path) -> None:
    (tmp_path / "python-001-x").mkdir()
    with pytest.raises(ProblemLoadError, match=r"missing problem\.yaml"):
        load_problem_dir(tmp_path / "python-001-x")


# ---------------------------------------------------------------- version


def test_problem_version_is_stable_and_content_sensitive(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    v1 = problem_version(root)
    assert len(v1) == 12
    assert all(c in "0123456789abcdef" for c in v1)
    assert problem_version(root) == v1

    (root / "__pycache__").mkdir()
    (root / "__pycache__" / "x.pyc").write_bytes(b"junk")
    (root / ".DS_Store").write_bytes(b"junk")
    assert problem_version(root) == v1  # junk ignored

    csv_path = root / "data" / "visible" / "sales.csv"
    csv_path.write_text(csv_path.read_text(encoding="utf-8") + "4,East,2026-01-04,1\n", encoding="utf-8")
    assert problem_version(root) != v1


def test_problem_version_depends_on_paths(make_python_problem: Callable[..., Path]) -> None:
    root = make_python_problem()
    v1 = problem_version(root)
    (root / "wrong_solutions" / "keeps_null_region.py").rename(root / "wrong_solutions" / "renamed.py")
    assert problem_version(root) != v1


# ---------------------------------------------------------------- real problems/ (no engine needed)


def test_repo_has_problems() -> None:
    assert len(discover_problem_dirs(PROBLEMS_DIR)) >= 13


def test_repo_layout_is_valid() -> None:
    assert layout_errors(PROBLEMS_DIR) == []
    # Every topic teaches something: problems, or a lesson with quizzes (theory-only courses and lesson-only topics).
    for t in discover_topics(PROBLEMS_DIR):
        folder = PROBLEMS_DIR / t.slug
        lesson = (folder / "lesson.md").is_file() and any((folder / "quizzes").glob("*.yaml"))
        assert t.problem_dirs or lesson, f"{t.slug} has neither problems nor a lesson with a quiz"
        if t.spec.course not in THEORY_ONLY_COURSES | MIXED_COURSES:
            assert t.problem_dirs, f"{t.slug} has no problems"


@pytest.mark.parametrize("problem_dir", problem_params())
def test_repo_problem_loads(problem_dir: Path) -> None:
    prob = load_problem_dir(problem_dir)
    assert prob.topic is not None, f"{prob.slug} is not inside a topic folder"
    # The problem type must be one its topic's course allows (stats topics hold python problems).
    assert prob.spec.type.value in course_problem_types(prob.topic.course)
    if prob.spec.type is ProblemType.SQL:
        assert prob.spec.dialect == "postgres"
    assert prob.wrong_solution_paths, f"{prob.slug} has no wrong_solutions"


def test_editorial_is_optional_and_read_as_text(tmp_path: Path) -> None:
    import shutil

    from grader.loader import EDITORIAL_FILE, load_problem_dir

    repo_problem = Path(__file__).resolve().parents[3] / "problems" / "intro-to-sql" / "sql-101-product-list-aliases"
    topic_dir = tmp_path / "intro-to-sql"
    topic_dir.mkdir()
    shutil.copy(repo_problem.parent / "topic.yaml", topic_dir / "topic.yaml")
    problem_dir = topic_dir / repo_problem.name
    shutil.copytree(repo_problem, problem_dir)
    (problem_dir / EDITORIAL_FILE).unlink(missing_ok=True)

    assert load_problem_dir(problem_dir).read_editorial() == ""
    (problem_dir / EDITORIAL_FILE).write_text("## Approach\n\n1. Pick the columns.\n", encoding="utf-8")
    assert load_problem_dir(problem_dir).read_editorial().startswith("## Approach")


def test_problem_type_must_match_topic_course(tmp_path: Path, make_python_problem: Callable[..., Path]) -> None:
    src = make_python_problem()
    topic = _make_topic(tmp_path / "problems", "intro-to-sql", 1, "Introduction to SQL", course="sql")
    shutil.move(str(src), str(topic / src.name))
    assert any("cannot live in a sql course topic" in e for e in layout_errors(tmp_path / "problems"))


def test_topic_course_and_vietnamese_fields() -> None:
    spec = TopicSpec.model_validate(
        {"slug": "pandas-fundamentals", "title": "pandas Fundamentals", "order": 101, "course": "python",
         "title_vi": "Nền tảng pandas", "description_vi": "Chọn, lọc, sắp xếp"}
    )
    assert spec.course == "python" and spec.title_vi == "Nền tảng pandas"
    assert TopicSpec.model_validate({"slug": "a", "title": "x", "order": 1}).course == "sql"
    with pytest.raises(Exception):
        TopicSpec.model_validate({"slug": "a", "title": "x", "order": 1, "course": "r"})
