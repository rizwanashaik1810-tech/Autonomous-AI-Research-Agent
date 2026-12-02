import agent

# Store the original search function
original_web_search = agent.web_search

# Capture the fallback query
captured_queries = []

# Simulate a successful search response
def fake_web_search(query):
    captured_queries.append(query)

    return [
        {
            "title": "Healthcare AI Research",
            "url": "https://example.com",
            "snippet": "Test result about AI applications in healthcare."
        }
    ]

try:
    # Replace real search with our simulated search
    agent.web_search = fake_web_search

    result = agent.recover_failed_search(
        "systematic review artificial intelligence applications",
        "Research the applications of artificial intelligence in healthcare"
    )

    print("\n========== FALLBACK VERIFICATION ==========")
    print("Fallback query:", captured_queries[0])
    print("Recovery status:", result.get("recovered"))

    assert "healthcare" in captured_queries[0].lower()
    assert "artificial intelligence" in captured_queries[0].lower()
    assert result.get("recovered") is True

    print("\nSUCCESS: Fallback preserved the research topic!")

finally:
    # Restore the original search function
    agent.web_search = original_web_search