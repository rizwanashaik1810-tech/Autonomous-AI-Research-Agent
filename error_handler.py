import json

from config import GROQ_MODEL, MAX_TOOL_RETRIES
from llm_client import client
from tools import web_search, calculate


def repair_tool_call(step, tool_name, tool_input, error):
    """
    Ask the AI to correct a failed tool call.
    """

    prompt = f"""
    You are an AI tool-recovery assistant.

    A tool execution has failed.

    Research step: {step}
    Failed tool: {tool_name}
    Failed input: {tool_input}
    Error: {error}

    Available tools:
    - web_search: searches the internet.
    - calculator: performs basic mathematical calculations.

    Correct the failed tool call.

    Return ONLY valid JSON:
    {{
        "tool": "web_search",
        "input": "corrected search query"
    }}
    """

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    result = response.choices[0].message.content.strip()

    if result.startswith("```"):
        result = result.replace("```json", "").replace("```", "").strip()

    decision = json.loads(result)

    if decision.get("tool") not in ["web_search", "calculator"]:
        raise ValueError("AI selected an unsupported recovery tool.")

    if not isinstance(decision.get("input"), str) or not decision["input"].strip():
        raise ValueError("AI returned an empty recovery input.")

    return decision


def execute_tool(tool_name, tool_input):
    """
    Execute the selected tool and detect failures.
    """

    if tool_name == "web_search":
        result = web_search(tool_input)

        if isinstance(result, dict) and "error" in result:
            raise RuntimeError(result["error"])

        if not result:
            raise RuntimeError("Web search returned no results.")

        return result

    elif tool_name == "calculator":
        result = calculate(tool_input)

        if isinstance(result, str) and result.startswith("Calculation failed:"):
            raise RuntimeError(result)

        return result

    else:
        raise ValueError("Unknown tool selected.")


def execute_with_recovery(step, tool_name, tool_input):
    """
    Execute a tool and try AI-assisted recovery after failure.
    """

    attempts = 0
    current_tool = tool_name
    current_input = tool_input

    while attempts <= MAX_TOOL_RETRIES:

        try:
            print(f"[ATTEMPT {attempts + 1}] Running {current_tool}")

            result = execute_tool(current_tool, current_input)

            print("[SUCCESS] Tool executed successfully.")

            return {
                "status": "success",
                "tool": current_tool,
                "input": current_input,
                "result": result,
                "attempts": attempts + 1
            }

        except Exception as error:

            print("[FAILURE]", error)

            if attempts >= MAX_TOOL_RETRIES:
                print("[RECOVERY FAILED] Retry limit reached.")

                return {
                    "status": "failed",
                    "tool": current_tool,
                    "input": current_input,
                    "error": str(error),
                    "attempts": attempts + 1
                }

            print("[SELF-CORRECTION] Asking AI to repair the tool call...")

            try:
                corrected = repair_tool_call(
                    step,
                    current_tool,
                    current_input,
                    str(error)
                )

                current_tool = corrected["tool"]
                current_input = corrected["input"]

            except Exception as repair_error:

                print("[REPAIR ERROR]", repair_error)

                return {
                    "status": "failed",
                    "tool": current_tool,
                    "input": current_input,
                    "error": str(repair_error),
                    "attempts": attempts + 1
                }

            attempts += 1