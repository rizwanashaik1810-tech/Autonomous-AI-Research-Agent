import json
from config import GROQ_MODEL, MAX_PLAN_STEPS
from llm_client import client


def create_plan(user_goal):
    """
    Convert the user's goal into a list of research steps.
    """

    system_prompt = f"""
    You are an autonomous AI research planner.

    Your task is to break the user's goal into clear,
    logical research steps.

    Rules:
    1. Create a maximum of {MAX_PLAN_STEPS} steps.
    2. Each step must be simple and actionable.
    3. Steps should follow a logical order.
    4. Return only valid JSON.

    Use this JSON format:
    {{
        "goal": "user's goal",
        "steps": [
            "step 1",
            "step 2",
            "step 3"
        ]
    }}
    """

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_goal}
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
        max_tokens=1024
    )

    result = response.choices[0].message.content

    try:
        plan = json.loads(result)

        if not isinstance(plan, dict):
            raise ValueError("Plan must be a JSON object.")

        steps = plan.get("steps")

        if not isinstance(steps, list) or not steps:
            raise ValueError("The planner did not return valid steps.")

        if not all(isinstance(step, str) and step.strip() for step in steps):
            raise ValueError("Every plan step must be non-empty text.")
        
        # Remove duplicate steps while preserving their order.
        steps = list(dict.fromkeys(
                    step.strip() for step in steps
                    if isinstance(step, str) and step.strip()
                ))
        
        if len(steps) > MAX_PLAN_STEPS:
                    steps = steps[:MAX_PLAN_STEPS]
        
        return {
            "goal": user_goal,
            "steps": steps
        }

    except (json.JSONDecodeError, ValueError) as error:
        raise ValueError(f"Could not create a valid plan: {error}")