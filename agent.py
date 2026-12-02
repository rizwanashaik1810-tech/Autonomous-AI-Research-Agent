import json

from config import GROQ_MODEL, MAX_TOOL_RETRIES
from llm_client import client
from planner import create_plan
from tools import web_search, calculate


def choose_tool(step, user_goal):
    """
    Ask the AI which tool should handle this plan step.
    """

    prompt = f"""
You are selecting a tool for an autonomous research agent.

Main research goal:
{user_goal}

Current research step:
{step}

Available tools:
1. web_search - searches the internet for information.
2. calculator - performs mathematical calculations.

Instructions:
- Select the most appropriate tool for the current step.
- For web searches, create a specific query related to the main research goal.
- Do not generate generic queries unrelated to the research topic.
- Prefer academic papers, systematic reviews, trusted medical
  organizations, government sources, and hospital case studies.
- Include relevant healthcare AI terms when the research goal
  is about artificial intelligence in healthcare.
- For impact analysis, search for measurable evidence such as
  diagnostic accuracy, cost-effectiveness, and patient outcomes.

Return ONLY valid JSON in this format:
{{
    "tool": "web_search",
    "input": "specific research query"
}}

If the step requires calculation, use:
{{
    "tool": "calculator",
    "input": "25 * 4"
}}

Do not return any explanation.
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    result = response.choices[0].message.content.strip()

    # Remove Markdown code fences if the AI includes them.
    if result.startswith("```"):
        result = result.replace("```json", "").replace("```", "").strip()

    decision = json.loads(result)

    if decision.get("tool") not in ["web_search", "calculator"]:
        raise ValueError("AI selected an unsupported tool.")

    if not isinstance(decision.get("input"), str) or not decision["input"].strip():
        raise ValueError("AI did not provide a valid tool input.")

    return decision


def execute_tool_with_retry(tool_name, tool_input):
    """
    Execute a tool and retry if it fails.
    """

    for attempt in range(MAX_TOOL_RETRIES + 1):
        try:
            if tool_name == "web_search":
                result = web_search(tool_input)

                # Treat an error response as a failed attempt.
                if isinstance(result, dict) and "error" in result:
                    raise RuntimeError(result["error"])

                if not result:
                    raise RuntimeError("Search returned no results.")

                return result

            elif tool_name == "calculator":
                result = calculate(tool_input)

                if isinstance(result, str) and result.startswith("Calculation failed:"):
                    raise RuntimeError(result)

                return result

            else:
                raise ValueError(f"Unsupported tool: {tool_name}")

        except Exception as error:
            print(f"[RETRY] Attempt {attempt + 1} failed: {error}")

            if attempt == MAX_TOOL_RETRIES:
                return {
                    "error": str(error),
                    "recovered": False
                }

    return {"error": "Tool execution failed.", "recovered": False}


def recover_failed_search(query, user_goal=""):
    """
    Recover from a failed search while preserving the research topic.
    """

    words = query.split()
    shorter_words = words[:5]

    goal_lower = user_goal.lower()
    query_lower = " ".join(shorter_words).lower()

    # Preserve important topic keywords from the original research goal.
    topic_keywords = [
        "healthcare",
        "medical",
        "clinical",
        "patient",
        "hospital"
    ]

    for keyword in topic_keywords:
        if keyword in goal_lower and keyword not in query_lower:
            shorter_words.append(keyword)
            query_lower = " ".join(shorter_words).lower()

    # Preserve the AI context even if it was missing from the query.
    if (
        "artificial intelligence" in goal_lower
        and "artificial intelligence" not in query_lower
    ):
        shorter_words.append("artificial intelligence")

    shorter_query = " ".join(shorter_words)

    print("[RECOVERY] Trying a topic-focused fallback search...")
    print(f"[RECOVERY QUERY] {shorter_query}")

    result = web_search(shorter_query)

    if isinstance(result, dict) and "error" in result:
        return {
            "error": result["error"],
            "recovered": False
        }

    if not result:
        return {
            "error": "Fallback search returned no results.",
            "recovered": False
        }

    return {
        "recovered": True,
        "fallback_query": shorter_query,
        "results": result
    }


def run_agent(user_goal):
    """
    Run the autonomous research workflow.
    """

    print("\n========== AUTONOMOUS AI RESEARCH AGENT ==========")
    print("\nUSER GOAL:")
    print(user_goal)

    # Step 1: Create a plan.
    print("\n[PLANNING] Creating research plan...")

    plan = create_plan(user_goal)

    print("\n[PLAN GENERATED]")
    for number, step in enumerate(plan["steps"], start=1):
        print(f"{number}. {step}")

    # Step 2: Execute the plan.
    all_results = []

    print("\n[EXECUTION STARTED]")

    for number, step in enumerate(plan["steps"], start=1):

        print(f"\nStep {number}: {step}")

        try:
            # Handle final compilation without selecting a tool.
            step_lower = step.lower()

            is_compilation_step = any(phrase in step_lower for phrase in [
                "summarize findings",
                "summarize the findings",
                "synthesize findings",
                "compile findings into",
                "prepare a final report",
                "generate a final report"
            ])

            if is_compilation_step:
                print("[ACTION] Compiling collected research results...")

                result = {
                    "type": "compilation",
                    "message": "Research findings collected for the final report.",
                }

            else:
                decision = choose_tool(step, user_goal)

                selected_tool = decision["tool"]
                tool_input = decision["input"]

                print(f"[TOOL SELECTED] {selected_tool}")
                print(f"[TOOL INPUT] {tool_input}")

                result = execute_tool_with_retry(
                    selected_tool,
                    tool_input
                )

                if (
                    selected_tool == "web_search"
                    and isinstance(result, dict)
                    and result.get("recovered") is False
                ):
                    result = recover_failed_search(tool_input, user_goal)

                if isinstance(result, dict) and result.get("error"):
                    print("[TOOL FAILED] The tool could not complete this step.")

                elif isinstance(result, dict) and result.get("recovered") is True:
                    print("[TOOL RECOVERED] Search completed using fallback.")

                else:
                    print("[TOOL SUCCESS] Tool execution completed successfully.")

        except Exception as error:

            print("[AGENT ERROR]", error)

            result = {
                "error": str(error),
                "recovered": False
            }

        all_results.append({
            "step": step,
            "result": result
        })

    print("\n[EXECUTION COMPLETED]")

    return {
        "goal": user_goal,
        "plan": plan["steps"],
        "results": all_results
    }
