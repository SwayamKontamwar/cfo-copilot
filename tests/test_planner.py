import pytest
from agent import planner

def test_classify_intent():
    assert planner.classify_intent("What was June 2025 revenue vs budget?") == "revenue_vs_budget"
    assert planner.classify_intent("Show me gross margin trends") == "gross_margin_trend"
    assert planner.classify_intent("Break down Opex by category for June") == "opex_breakdown"
    assert planner.classify_intent("What is our cash runway right now?") == "cash_runway"
    assert planner.classify_intent("Show EBITDA trend") == "ebitda_trend"
    assert planner.classify_intent("Some unrelated question") == "unknown"

def test_extract_month():
    assert planner.extract_month("What was June 2025 revenue vs budget?") == "2025-06"
    assert planner.extract_month("Show me gross margin for December 2024") == "2024-12"
    assert planner.extract_month("Break down Opex by category for March 2023") == "2023-03"
    assert planner.extract_month("No month here") is None

