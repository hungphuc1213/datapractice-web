# apps/api/tests/test_sanity_content.py — Sanity -> DB conversion, quiz validation, webhook signature (no network, no DB).
import base64, hashlib, hmac, json, time
from pathlib import Path

from app.services import sanity_content as sc

def _choice(prompt="Q?", correct=0, n=3):
    return {"_type": "choiceQuestion", "prompt": prompt, "explanation": "because",
            "options": [{"text": f"opt {i}", "textVi": "", "isCorrect": i == correct} for i in range(n)]}

def test_choice_answer_index_and_trim():
    q = sc.quiz_from_doc({"slug": "a-quiz-1", "title": " T ", "questions": [_choice(correct=2)]})
    assert q["title"] == "T" and q["questions"][0]["answer"] == 2 and q["questions"][0]["options_vi"] == []

def test_two_correct_options_are_skipped():
    doc = {"slug": "a-quiz-1", "title": "T", "questions": [_choice()]}
    doc["questions"][0]["options"][1]["isCorrect"] = True
    report = sc.SyncReport()
    topics, quizzes = sc.prepare({"quizzes": [doc]}, report)
    assert quizzes == [] and report.skipped and report.skipped[0].startswith("a-quiz-1")

def test_order_question_keeps_indentation():
    doc = {"slug": "a-quiz-1", "title": "T", "questions": [
        {"_type": "orderQuestion", "prompt": "Order", "explanation": "e", "code": True,
         "items": ["def f():", "    x = 1  ", "    return x"], "itemsVi": []}]}
    report = sc.SyncReport()
    _, quizzes = sc.prepare({"quizzes": [doc]}, report)
    assert not report.skipped
    assert quizzes[0]["questions"][0]["items"] == ["def f():", "    x = 1", "    return x"]

def test_topic_without_english_title_is_skipped():
    report = sc.SyncReport()
    topics, _ = sc.prepare({"topics": [{"slug": "x", "title": "  ", "lessonMd": "# L"}]}, report)
    assert topics == [] and report.skipped == ["x: thiếu tên tiếng Anh"]

def _header(secret, body, ts_ms):
    sig = base64.urlsafe_b64encode(hmac.new(secret.encode(), f"{ts_ms}.".encode() + body, hashlib.sha256).digest()).decode().rstrip("=")
    return f"t={ts_ms},v1={sig}"

def test_signature():
    body = b'{"_id":"private.quiz.x"}'
    ts = int(time.time() * 1000)
    assert sc.verify_signature(_header("s3cret", body, ts), body, "s3cret")
    assert not sc.verify_signature(_header("s3cret", body, ts), body + b" ", "s3cret")
    assert not sc.verify_signature(_header("other", body, ts), body, "s3cret")
    assert not sc.verify_signature(_header("s3cret", body, ts - 3_600_000), body, "s3cret")
    assert not sc.verify_signature(None, body, "s3cret") and not sc.verify_signature("garbage", body, "s3cret")


def test_choice_question_keeps_picture():
    doc = {
        "_type": "choiceQuestion", "prompt": "Pick", "image": "/pbi/model.webp", "imageAlt": "Model", "imageAltVi": "Mô hình",
        "options": [{"text": "a", "isCorrect": True}, {"text": "b"}],
    }  # fmt: skip
    q = sc.quiz_from_doc({"slug": "a-quiz-1", "title": "T", "questions": [doc]})["questions"][0]
    assert (q["image"], q["image_alt"], q["image_alt_vi"]) == ("/pbi/model.webp", "Model", "Mô hình")
