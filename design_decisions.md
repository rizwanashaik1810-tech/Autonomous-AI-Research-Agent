
# Design Decisions, Limitations and Future Work

## 1. Design Decisions

### Python
Python was selected because it is beginner-friendly and
provides libraries for AI integration, web search and testing.

### Groq LLM API
Groq was selected to provide natural-language reasoning
and research planning through an LLM.

### Tool-Based Architecture
The application separates web search and calculator
functions into independent tools.

### JSON Planning
The planner returns structured JSON so that the agent
can process individual research steps.

### Retry Mechanism
The agent retries failed tool executions to improve
reliability.

### Fallback Mechanism
If web search fails after retries, the agent creates
a topic-focused fallback query. It preserves important
keywords from the original research goal to improve
search relevance and recovery.

### Structured Reports
The application generates Markdown and JSON reports
for readability and machine processing.

### Autonomous Tool Selection
The agent uses the LLM to select suitable tools
based on the research plan and the original user goal.
This reduces the need for manual tool selection.

## 2. Limitations

- Web search depends on internet availability.
- LLM output may sometimes be inaccurate.
- Search results require independent verification.
- The current agent uses a limited number of tools.
- Fallback search uses a simple shorter-query strategy.
- API usage is subject to provider limits and availability.

## 3. Future Improvements

- Add source credibility verification.
- Add more tools and research capabilities.
- Implement more advanced task replanning.
- Improve memory across research steps.
- Add a graphical user interface.
- Add more comprehensive automated tests.
