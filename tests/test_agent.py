
from unittest.mock import patch

from agent import execute_tool_with_retry, recover_failed_search


def test_calculator_success():
    result = execute_tool_with_retry("calculator", "25 * 4")

    assert result == 100


def test_search_retries_after_failure():
    fake_results = [
        {"title": "AI Healthcare", "url": "https://example.com",
         "snippet": "AI healthcare information"}
    ]

    with patch(
        "agent.web_search",
        side_effect=[
            {"error": "Temporary search failure"},
            fake_results
        ]
    ):
        result = execute_tool_with_retry(
            "web_search",
            "AI in healthcare"
        )

    assert result == fake_results


def test_fallback_search():
    fake_results = [
        {"title": "Healthcare AI", "url": "https://example.com",
         "snippet": "Information about healthcare AI"}
    ]

    with patch("agent.web_search", return_value=fake_results):
        result = recover_failed_search(
            "Research the benefits of artificial intelligence in healthcare"
        )

    assert result["recovered"] is True
    assert len(result["results"]) > 0
