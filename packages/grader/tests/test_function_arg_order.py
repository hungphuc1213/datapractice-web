# packages/grader/tests/test_function_arg_order.py
"""Positional argument order of pyfunc problems survives the JSONB round trip (bug fixed 2026-12-03).

PostgreSQL JSONB re-sorts object keys (shorter keys first), so checker.function.args {price, qty} came
back as {qty, price} and order_total(price, qty) was called as order_total(qty, price): the reference
solution failed on the site while validation (which reads problem.yaml) passed.
"""

from __future__ import annotations

import json

import pytest

from grader.spec import CheckerConfig, FunctionSpec, with_arg_order


def _jsonb(obj: dict) -> dict:
    """Mimic JSONB: keys of every object sorted by (length, bytes)."""
    if isinstance(obj, dict):
        return {k: _jsonb(obj[k]) for k in sorted(obj, key=lambda k: (len(k.encode()), k.encode()))}
    if isinstance(obj, list):
        return [_jsonb(v) for v in obj]
    return obj


def test_arg_order_is_filled_from_the_yaml_order():
    spec = FunctionSpec.model_validate({"entry": "count_keyword", "args": {"reviews": "list", "keyword": "scalar"}})
    assert spec.arg_order == ["reviews", "keyword"]
    assert list(spec.args) == ["reviews", "keyword"]


def test_arg_order_wins_over_a_resorted_args_dict():
    cfg = CheckerConfig.model_validate({"function": {"entry": "order_total", "args": {"price": "scalar", "qty": "scalar"}}})
    stored = _jsonb(json.loads(cfg.model_dump_json()))
    assert list(stored["function"]["args"]) == ["qty", "price"]  # what the DB gives back
    back = CheckerConfig.model_validate(stored)
    assert list(back.function.args) == ["price", "qty"]
    assert back.function.arg_order == ["price", "qty"]


def test_arg_order_must_match_args():
    with pytest.raises(ValueError):
        FunctionSpec.model_validate({"entry": "f", "args": {"a": "scalar", "b": "scalar"}, "arg_order": ["a", "c"]})


def test_with_arg_order_repairs_rows_synced_before_the_fix():
    # old row: no arg_order, args re-sorted by JSONB; tables_schema is plain JSON in declaration order
    old = {"order_matters": True, "function": {"entry": "months_to_goal", "args": {"goal": "scalar", "rate": "scalar", "deposit": "scalar"}}}
    tables = {"deposit": {"deposit": "INTEGER"}, "rate": {"rate": "NUMERIC"}, "goal": {"goal": "INTEGER"}}
    fixed = CheckerConfig.model_validate(with_arg_order(old, tables))
    assert list(fixed.function.args) == ["deposit", "rate", "goal"]


def test_with_arg_order_keeps_an_existing_order_and_non_function_configs():
    cfg = {"function": {"entry": "f", "args": {"b": "scalar", "a": "scalar"}, "arg_order": ["a", "b"]}}
    assert with_arg_order(cfg, {"b": {}, "a": {}}) is cfg
    plain = {"order_matters": False}
    assert with_arg_order(plain, {}) is plain
