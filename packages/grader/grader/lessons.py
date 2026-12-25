# packages/grader/grader/lessons.py
"""Theory lesson + quizzes of a topic (problem-as-code, next to the topic's problems).

    problems/<topic>/lesson.md          theory, English (original)
    problems/<topic>/lesson.vi.md       Vietnamese translation (optional; "" = show English)
    problems/<topic>/quizzes/<slug>.yaml  1-2 quizzes per topic, multiple choice, one right answer

Quiz yaml:
    slug: intro-to-sql-quiz-1           # unique across the repo, = file name
    title: "..."; title_vi: "..."
    questions:
      - prompt: "..."      prompt_vi: "..."
        options: [a, b, c, d]   options_vi: [...]   # same length (2-6)
        answer: 1                                   # 0-based index of the right option
        explanation: "..."   explanation_vi: "..."
      - kind: order                                 # drag and drop (decision 2026-11-24)
        prompt: "..."
        items: ["def total(xs):", "    s = 0", ...] # the CORRECT order; shuffled by the API
        code: true                                  # Parsons: learners also set indentation
        explanation: "..."
The answer key never leaves the backend: the API strips it and grades attempts server-side.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Any, Literal
from pathlib import Path

import yaml
from pydantic import BaseModel, Field, ValidationError, model_validator

LESSON_FILE = "lesson.md"
LESSON_VI_FILE = "lesson.vi.md"
QUIZ_DIR = "quizzes"


class QuizQuestion(BaseModel):
    """One question. kind "choice" (default): pick one option. kind "order": put `items` in order
    (drag and drop on the web). `items` are written in the CORRECT order; the API shuffles them.
    With `code: true` the items are code lines (Parsons problem): their leading spaces (4 per level)
    are stripped on the web and the learner also sets the indentation. `image`: optional picture above the question."""

    kind: Literal["choice", "order"] = "choice"
    prompt: str = Field(min_length=1)
    prompt_vi: str = ""
    options: list[str] = Field(default_factory=list, max_length=6)
    options_vi: list[str] = []
    answer: int | None = Field(default=None, ge=0)
    items: list[str] = Field(default_factory=list, max_length=12)
    items_vi: list[str] = []
    code: bool = False
    explanation: str = Field(min_length=1)
    explanation_vi: str = ""
    image: str = Field(default="", pattern=r"^(/[a-z0-9/_.-]+\.(webp|png|svg))?$")  # picture above the question
    image_alt: str = ""
    image_alt_vi: str = ""
    image_vi: str = Field(default="", pattern=r"^(/[a-z0-9/_.-]+\.(webp|png|svg))?$")  # the same picture with Vietnamese labels

    @model_validator(mode="after")
    def _check(self) -> QuizQuestion:
        if self.kind == "order":
            if len(self.items) < 3:
                raise ValueError("an order question needs at least 3 items")
            if self.options or self.answer is not None:
                raise ValueError("an order question has items, not options / answer")
            if self.items_vi and len(self.items_vi) != len(self.items):
                raise ValueError("items_vi must have as many items as items")
            if len({i.strip() for i in self.items}) != len(self.items):
                raise ValueError("items must be different (ignoring indentation)")
            if self.code:
                bad = [i for i in self.items if (len(i) - len(i.lstrip(" "))) % 4]
                if bad:
                    raise ValueError(f"code items must be indented by multiples of 4 spaces: {bad}")
            return self
        if len(self.options) < 2:
            raise ValueError("a choice question needs 2-6 options")
        if self.answer is None:
            raise ValueError("a choice question needs `answer`")
        if self.answer >= len(self.options):
            raise ValueError(f"answer {self.answer} is not an option index (0..{len(self.options) - 1})")
        if self.options_vi and len(self.options_vi) != len(self.options):
            raise ValueError("options_vi must have as many items as options")
        if len(set(self.options)) != len(self.options):
            raise ValueError("options must be different")
        return self

    @property
    def indents(self) -> list[int]:
        """Indentation level of each item in the correct order (code order questions)."""
        return [(len(i) - len(i.lstrip(" "))) // 4 for i in self.items]


def order_permutation(quiz_slug: str, index: int, n: int) -> list[int]:
    """Deterministic shuffle of an order question: position p shows original item perm[p].
    Never the identity (the learner must do something)."""
    perm = list(range(n))
    random.Random(f"{quiz_slug}:{index}").shuffle(perm)
    if perm == list(range(n)):
        perm = perm[1:] + perm[:1]
    return perm


def order_correct(
    question: QuizQuestion, perm: list[int], order: list[int], indents: list[int] | None
) -> bool:
    """`order` lists shown positions in the learner's sequence; `indents` their levels (code only)."""
    n = len(question.items)
    if sorted(order) != list(range(n)):
        return False
    if [perm[p] for p in order] != list(range(n)):
        return False
    if question.code:
        return indents is not None and list(indents) == question.indents
    return True


class QuizSpec(BaseModel):
    slug: str = Field(pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    title: str = Field(min_length=1)
    title_vi: str = ""
    questions: list[QuizQuestion] = Field(min_length=1, max_length=20)


@dataclass(frozen=True)
class TopicLearning:
    lesson_md: str
    lesson_md_vi: str
    quizzes: tuple[QuizSpec, ...]


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip() if path.is_file() else ""


def load_topic_learning(topic_dir: str | Path) -> TopicLearning:
    """Lesson + quizzes of one topic folder (raises ValueError with all problems found)."""
    root = Path(topic_dir)
    quizzes: list[QuizSpec] = []
    errors: list[str] = []
    for path in sorted((root / QUIZ_DIR).glob("*.yaml")) if (root / QUIZ_DIR).is_dir() else []:
        try:
            spec = QuizSpec.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")) or {})
        except ValidationError as exc:
            errors += [f"{QUIZ_DIR}/{path.name}: {'.'.join(map(str, e['loc']))}: {e['msg']}" for e in exc.errors()]
            continue
        if spec.slug != path.stem:
            errors.append(f"{QUIZ_DIR}/{path.name}: slug {spec.slug!r} must equal the file name")
        quizzes.append(spec)
    if errors:
        raise ValueError("; ".join(errors))
    return TopicLearning(_read(root / LESSON_FILE), _read(root / LESSON_VI_FILE), tuple(quizzes))


def learning_errors(problems_root: str | Path) -> list[str]:
    """Invalid quiz files and quiz slugs used twice, for every topic folder (empty = OK)."""
    errors: list[str] = []
    seen: dict[str, str] = {}
    for topic in sorted(p for p in Path(problems_root).iterdir() if (p / "topic.yaml").is_file()):
        try:
            learning = load_topic_learning(topic)
        except ValueError as exc:
            errors.append(f"{topic.name}/: {exc}")
            continue
        for quiz in learning.quizzes:
            if quiz.slug in seen:
                errors.append(f"{topic.name}/{QUIZ_DIR}/{quiz.slug}.yaml: slug already used in {seen[quiz.slug]}/")
            seen[quiz.slug] = topic.name
    return errors


def grade_quiz(quiz: QuizSpec | dict, answers: list[Any]) -> tuple[int, list[bool]]:
    """(score 0-100 rounded down, per-question correctness). Missing / extra answers count as wrong.

    Choice answers are option indexes; order answers are {"order": [...], "indents": [...]} in shown
    positions (see order_permutation; a QuizSpec is needed for its slug)."""
    if isinstance(quiz, QuizSpec):
        slug, questions = quiz.slug, quiz.questions
    else:
        slug, questions = "", [QuizQuestion.model_validate(q) for q in quiz]
    correct: list[bool] = []
    for i, q in enumerate(questions):
        given = answers[i] if i < len(answers) else None
        if q.kind == "order":
            ok = isinstance(given, dict) and order_correct(
                q, order_permutation(slug, i, len(q.items)), list(given.get("order") or []), given.get("indents")
            )
        else:
            ok = given is not None and given == q.answer
        correct.append(ok)
    return 100 * sum(correct) // len(questions), correct
