# apps/api/tests/test_function_signature_order.py
"""The function signature shown to learners keeps the declared argument order (JSONB re-sorts args)."""

from __future__ import annotations

from app.services.catalog import _function_public, with_arg_order


def test_signature_follows_tables_when_arg_order_is_missing():
    checker = {"function": {"entry": "order_total", "args": {"qty": "scalar", "price": "scalar"}}}
    tables = {"price": {"price": "INTEGER"}, "qty": {"qty": "INTEGER"}}
    fn = _function_public(with_arg_order(checker, tables)["function"])
    assert fn is not None and list(fn.args) == ["price", "qty"]


def test_signature_follows_arg_order():
    fn = _function_public({"entry": "f", "args": {"keyword": "scalar", "reviews": "list"}, "arg_order": ["reviews", "keyword"]})
    assert fn is not None and list(fn.args) == ["reviews", "keyword"]
