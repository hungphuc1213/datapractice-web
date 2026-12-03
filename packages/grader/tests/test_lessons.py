# packages/grader/tests/test_lessons.py
"""Lesson / quiz files of a topic and quiz grading."""

from __future__ import annotations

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
