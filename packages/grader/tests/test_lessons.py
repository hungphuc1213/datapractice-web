# packages/grader/tests/test_lessons.py
"""Lesson / quiz files of a topic and quiz grading."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from grader.lessons import grade_quiz, learning_errors, load_topic_learning

QUIZ = """slug: demo-quiz-1
title: Demo quiz
title_vi: Quiz mẫu
questions:
  - prompt: "Which clause filters rows?"
    prompt_vi: "Mệnh đề nào lọc dòng?"
    options: [SELECT, WHERE, ORDER BY]
    options_vi: [SELECT, WHERE, ORDER BY]
    answer: 1
    explanation: WHERE keeps the rows matching the condition.
    explanation_vi: WHERE giữ các dòng thỏa điều kiện.
  - prompt: "Sort descending?"
    options: [ASC, DESC]
    answer: 1
    explanation: DESC sorts from high to low.
"""


def _topic(tmp_path: Path, quiz: str = QUIZ, name: str = "demo-quiz-1") -> Path:
    topic = tmp_path / "demo"
    (topic / "quizzes").mkdir(parents=True)
    (topic / "topic.yaml").write_text("slug: demo\ntitle: Demo\norder: 1\n", encoding="utf-8")
    (topic / "lesson.md").write_text("# Lesson\n\nText\n", encoding="utf-8")
    (topic / "quizzes" / f"{name}.yaml").write_text(quiz, encoding="utf-8")
    return topic


def test_load_topic_learning(tmp_path: Path) -> None:
    learning = load_topic_learning(_topic(tmp_path))
    assert learning.lesson_md.startswith("# Lesson") and learning.lesson_md_vi == ""
    assert [q.slug for q in learning.quizzes] == ["demo-quiz-1"]
    assert learning.quizzes[0].questions[0].options_vi == ["SELECT", "WHERE", "ORDER BY"]


def test_invalid_quiz_reported(tmp_path: Path) -> None:
    _topic(tmp_path, QUIZ.replace("answer: 1\n    explanation: WHERE", "answer: 7\n    explanation: WHERE"))
    errors = learning_errors(tmp_path)
    assert len(errors) == 1 and "answer 7" in errors[0]
    with pytest.raises(ValueError):
        load_topic_learning(tmp_path / "demo")


def test_slug_must_match_file_name(tmp_path: Path) -> None:
    _topic(tmp_path, name="other-name")
    assert "must equal the file name" in learning_errors(tmp_path)[0]


def test_grade_quiz_rounds_down_and_handles_missing() -> None:
    quiz = load_topic_learning(_topic(Path(__import__("tempfile").mkdtemp()))).quizzes[0]
    assert grade_quiz(quiz, [1, 1]) == (100, [True, True])
    assert grade_quiz(quiz, [1, 0]) == (50, [True, False])
    assert grade_quiz(quiz, [1]) == (50, [True, False])
    assert grade_quiz([q.model_dump() for q in quiz.questions], [None, None]) == (0, [False, False])


def test_repo_lessons_and_quizzes_are_valid() -> None:
    root = Path(__file__).resolve().parents[3] / "problems"
    assert learning_errors(root) == []


def test_order_question_shuffle_and_grading() -> None:
    from grader.lessons import QuizQuestion, QuizSpec, grade_quiz, order_correct, order_permutation

    q = QuizQuestion.model_validate(
        {
            "kind": "order",
            "prompt": "Order the lines",
            "items": ["def total(xs):", "    s = 0", "    for x in xs:", "        s += x", "    return s"],
            "code": True,
            "explanation": "Loop then return.",
        }
    )
    assert q.indents == [0, 1, 1, 2, 1]
    perm = order_permutation("quiz-a", 0, 5)
    assert sorted(perm) == list(range(5)) and perm != list(range(5))
    assert order_permutation("quiz-a", 0, 5) == perm  # deterministic
    right = [perm.index(i) for i in range(5)]  # shown positions in the correct sequence
    assert order_correct(q, perm, right, [0, 1, 1, 2, 1])
    assert not order_correct(q, perm, right, [0, 1, 1, 1, 1])  # wrong indentation
    assert not order_correct(q, perm, right[::-1], [0, 1, 1, 2, 1])
    assert not order_correct(q, perm, right[:4], None)
    quiz = QuizSpec(slug="quiz-a", title="Q", questions=[q])
    assert grade_quiz(quiz, [{"order": right, "indents": [0, 1, 1, 2, 1]}]) == (100, [True])
    assert grade_quiz(quiz, [None]) == (0, [False])


def test_order_question_validation() -> None:
    import pytest

    from grader.lessons import QuizQuestion

    with pytest.raises(ValueError, match="at least 3"):
        QuizQuestion.model_validate({"kind": "order", "prompt": "p", "items": ["a", "b"], "explanation": "e"})
    with pytest.raises(ValueError, match="multiples of 4"):
        QuizQuestion.model_validate(
            {"kind": "order", "prompt": "p", "items": ["a", "  b", "c"], "code": True, "explanation": "e"}
        )
    with pytest.raises(ValueError, match="needs `answer`"):
        QuizQuestion.model_validate({"prompt": "p", "options": ["a", "b"], "explanation": "e"})


def test_question_picture_must_be_a_site_path() -> None:
    from grader.lessons import QuizQuestion

    base = {"prompt": "p", "options": ["a", "b"], "answer": 0, "explanation": "e"}
    assert QuizQuestion.model_validate({**base, "image": "/pbi/model.webp"}).image
    with pytest.raises(ValueError):
        QuizQuestion.model_validate({**base, "image": "https://example.com/a.webp"})


def test_every_power_bi_question_and_exercise_has_a_picture() -> None:
    repo = Path(__file__).resolve().parents[3]
    public = repo / "apps" / "web" / "public"
    topics = sorted((repo / "problems").glob("pbi-*"))
    quizzes = [q for t in topics for q in load_topic_learning(t).quizzes]
    assert {q.slug for q in quizzes} == {f"{t.name}-quiz-{n}" for t in topics for n in (1, 2)}
    for quiz in quizzes:
        assert len(quiz.questions) == 5, quiz.slug
        for q in quiz.questions:
            assert q.kind == "choice" and len(set(q.options)) == len(set(q.options_vi)) == 4, (quiz.slug, q.prompt)
            assert q.image and (public / q.image.lstrip("/")).is_file(), (quiz.slug, q.prompt)
            assert q.prompt_vi and q.explanation_vi and q.image_alt_vi, (quiz.slug, q.prompt)
    for statement in (repo / "problems").glob("pbi-*/pbi-*/statement*.md"):
        assert "](/pbi/" in statement.read_text(encoding="utf-8"), statement


def test_intermediate_power_bi_topics_are_complete() -> None:
    """Per topic a bilingual lesson, two quizzes of five A-D questions with their pictures, and exercises."""
    root = Path(__file__).resolve().parents[3]
    topics = sorted((root / "problems").glob("pbii-*"))
    assert len(topics) >= 3
    for topic in topics:
        learning = load_topic_learning(topic)
        assert learning.lesson_md and learning.lesson_md_vi, topic.name
        assert learning.lesson_md.count("```dax") == learning.lesson_md_vi.count("```dax"), topic.name
        assert [q.slug for q in learning.quizzes] == [f"{topic.name}-quiz-{n}" for n in (1, 2)]
        for quiz in learning.quizzes:
            assert len(quiz.questions) == 5, quiz.slug
            for q in quiz.questions:
                assert q.kind == "choice" and len(set(q.options)) == len(set(q.options_vi)) == 4, (quiz.slug, q.prompt)
                assert q.prompt_vi and q.explanation_vi, (quiz.slug, q.prompt)
                for image in filter(None, (q.image, q.image_vi)):
                    assert (root / "apps/web/public" / image.lstrip("/")).is_file(), image
                    # The other lesson figures print the explanation, so they would give the answer away.
                    assert not image.startswith("/lessons/") or "/unpivot." in image, (quiz.slug, image)
        for md in (learning.lesson_md, learning.lesson_md_vi):
            for image in re.findall(r"\]\((/[^)]+\.(?:svg|webp))\)", md):
                assert (root / "apps/web/public" / image.lstrip("/")).is_file(), image
        assert list(topic.glob("pbi-*/problem.yaml")), topic.name


def test_ai_course_is_complete() -> None:
    """AI for Data Analyst: per topic a bilingual lesson, two quizzes of five A-D questions and at least one exercise."""
    topics = sorted((Path(__file__).resolve().parents[3] / "problems").glob("ai-*"))
    assert len(topics) == 8
    for topic in topics:
        learning = load_topic_learning(topic)
        assert learning.lesson_md and learning.lesson_md_vi, topic.name
        assert [q.slug for q in learning.quizzes] == [f"{topic.name}-quiz-{n}" for n in (1, 2)]
        for quiz in learning.quizzes:
            assert len(quiz.questions) == 5, quiz.slug
            for q in quiz.questions:
                assert q.kind == "choice" and len(set(q.options)) == len(set(q.options_vi)) == 4, (quiz.slug, q.prompt)
                assert q.prompt_vi and q.explanation_vi, (quiz.slug, q.prompt)
        assert list(topic.glob("sql-*/problem.yaml")), topic.name


def test_domain_courses_are_complete() -> None:
    """Domain knowledge: eight courses of four topics; bilingual lesson, two A-D quizzes and two exercises per topic."""
    root = Path(__file__).resolve().parents[3]
    kinds: dict[str, set[str]] = {}
    for prefix in ("ecm", "bnk", "scm", "mkt", "hrm", "mfg", "sas", "hlc"):
        topics = sorted((root / "problems").glob(f"{prefix}-*"))
        assert len(topics) == 4, prefix
        for topic in topics:
            learning = load_topic_learning(topic)
            assert learning.lesson_md and learning.lesson_md_vi, topic.name
            assert [q.slug for q in learning.quizzes] == [f"{topic.name}-quiz-{n}" for n in (1, 2)]
            for quiz in learning.quizzes:
                assert len(quiz.questions) == 5, quiz.slug
                for q in quiz.questions:
                    assert q.kind == "choice" and len(set(q.options)) == len(set(q.options_vi)) == 4, (quiz.slug, q.prompt)
                    assert q.prompt_vi and q.explanation_vi, (quiz.slug, q.prompt)
                    assert not q.image or (root / "apps/web/public" / q.image.lstrip("/")).is_file(), q.image
            exercises = [d.parent.name for d in topic.glob("*/problem.yaml")]
            assert len(exercises) == 5, topic.name
            kinds.setdefault(prefix, set()).update(e.split("-")[0] for e in exercises)
    assert all(k == {"sql", "python", "excel"} for k in kinds.values()), kinds


def test_lesson_boxes_use_markers_the_site_can_draw() -> None:
    """components/lessons/Callout.tsx knows four boxes; any other marker would be shown as raw text."""
    root = Path(__file__).resolve().parents[3] / "problems"
    bad = []
    for path in sorted(root.glob("*/lesson*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*>\s*\[!(\w+)\](.*)", line)
            if m and (m[1] not in {"TRY", "ANSWER", "WARNING", "HINT"} or (m[1] in {"WARNING", "HINT"} and not m[2].strip())):
                bad.append(f"{path.parent.name}/{path.name}: {line}")
    assert bad == []
