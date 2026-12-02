
# Autonomous AI Research Agent

## 1. Project Overview

The Autonomous AI Research Agent is a Python-based application
that accepts a high-level research goal, creates a research plan,
selects suitable tools, executes tasks, handles failures, and
generates structured research reports.

## 2. Technologies Used

- Python 3.11 or newer (tested with Python 3.13.14)
- Groq API
- Large Language Model (LLM)
- DuckDuckGo Search (DDGS)
- Python AST
- Pytest
- JSON and Markdown

## 3. Main Features

- Natural-language goal input
- Automatic task planning
- Multiple tool selection
- Web search functionality
- Mathematical calculations
- Tool execution retries
- Fallback search mechanism
- Markdown and JSON report generation

## 4. Agent Workflow

1. Accept the user's research goal.
2. Generate a research plan using the LLM.
3. Select suitable tools for each task.
4. Execute web searches or calculations.
5. Retry failed tool operations.
6. Use fallback search when necessary.
7. Compile collected research findings.
8. Generate structured Markdown and JSON reports.

## 5. Project Structure

Autonomous_AI_Research_Agent/
│
├── main.py
├── agent.py
├── planner.py
├── tools.py
├── llm_client.py
├── config.py
├── report_generator.py
├── error_handler.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── design_decisions.md
│
├── tests/
│   ├── test_tools.py
│   └── test_agent.py
│
├── sample_runs/
│   ├── run1_success.txt
│   ├── run2_retry.txt
│   └── run3_fallback.txt
│
└── outputs/

## 6. System Architecture

![System Architecture](architecture.png)

## 7. Installation

Clone or download the project.

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## 8. Environment Configuration

Create a .env file in the project root.

Add:

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
MAX_PLAN_STEPS=6
MAX_SEARCH_RESULTS=5
MAX_TOOL_RETRIES=1

Never upload your actual API key to GitHub.

## 9. Run the Application

python main.py

Enter a research goal when prompted.

## 10. Testing

Run all tests:

python -m pytest -q

## 11. Output

The agent generates:

- Markdown research report
- JSON research report

Both files are saved in the outputs folder.

## 12. Sample Runs

See the sample_runs folder for:

- Successful execution
- Retry mechanism
- Fallback mechanism

## 13. Future Improvements

- Add more research tools
- Improve planning and task prioritization
- Add source credibility checking
- Support multiple research agents
- Add a graphical user interface

## 14. Limitations

- Research quality depends on available search results.
- Search snippets may not contain complete academic evidence.
- The agent does not independently verify every source.
- The agent cannot conduct real-world expert interviews.
- AI-generated summaries may require human review.
