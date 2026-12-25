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
    [
        "/api/topics",
        "/api/topics/joins-and-unions",
        "/api/problems",
        "/api/problems/sql-001-revenue",
        "/api/problems/sql-001-revenue/visible-data",
        "/api/auth/me",
    ],
)
def test_responses_contain_no_hidden_data(client: Any, path: str) -> None:
    body = client.get(path).text
    for name in FORBIDDEN_FIELDS:  # as a JSON key: "solution" is forbidden, the flag "solution_revealed" is not
        assert f'"{name}"' not in body, f"{name!r} leaked by {path}"
    for value in FORBIDDEN_VALUES:
        assert value not in body, f"{value!r} leaked by {path}"


def test_public_samples_never_list_hidden_tests() -> None:
    from app.services.catalog import public_samples

    info = [
        {"test_id": "visible", "hidden": False},
        {"test_id": "sample_2", "hidden": False},
        {"test_id": "sample_3", "hidden": False},
        {"test_id": "hidden_1", "hidden": True},
        {"test_id": "../evil", "hidden": False},
        {"test_id": "no_flag"},  # missing flag = treated as hidden
    ]
    assert public_samples("problems/p/v1/visible/", info) == [
        (2, "problems/p/v1/samples/sample_2/"),
        (3, "problems/p/v1/samples/sample_3/"),
    ]
    assert public_samples("weird-key", info) == []
