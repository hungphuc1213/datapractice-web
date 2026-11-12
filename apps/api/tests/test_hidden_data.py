# apps/api/tests/test_hidden_data.py
"""Architecture §8: nothing about hidden tests, grading keys or the checker internals may leave the API."""

from __future__ import annotations

import json
from typing import Any

import pytest

FORBIDDEN_FIELDS = ["data_key", "expected_key", "problem_tests", "checker_config", "solution", "password_hash"]
FORBIDDEN_VALUES = ["hidden_1", "expected.arrow", "/tests/", "float_tolerance", "practice-grading"]


def test_openapi_has_no_forbidden_fields(anon: Any) -> None:
    spec = json.dumps(anon.get("/api/openapi.json").json())
    for name in FORBIDDEN_FIELDS:
        assert f'"{name}"' not in spec, name


@pytest.mark.parametrize(
    "path",
    ["/api/topics", "/api/topics/joins-and-unions", "/api/problems", "/api/problems/sql-001-revenue",
     "/api/problems/sql-001-revenue/visible-data", "/api/auth/me"],
)
def test_responses_contain_no_hidden_data(client: Any, path: str) -> None:
    body = client.get(path).text
    for value in FORBIDDEN_FIELDS + FORBIDDEN_VALUES:
        assert value not in body, f"{value!r} leaked by {path}"
