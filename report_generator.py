

import json
import os
from datetime import datetime

from llm_client import client
from config import GROQ_MODEL


def generate_ai_summary(agent_data):
    """
    Use Groq to summarize collected research findings.
    """

    research_results = []

    for item in agent_data.get("results", []):
        step = item.get("step", "")
        result = item.get("result", "")

        if isinstance(result, list):
            for entry in result:
                if isinstance(entry, dict):
                    research_results.append({
                        "research_step": step,
                        "title": entry.get("title", ""),
                        "description": entry.get("snippet", ""),
                        "url": entry.get("url", "")
                    })

        elif isinstance(result, dict) and result.get("type") != "compilation":
            research_results.append({
                "research_step": step,
                "details": result
            })

    prompt = f"""
You are an AI research analyst.

Research goal:
{agent_data.get('goal', '')}

Collected research evidence:
{json.dumps(research_results, indent=2, ensure_ascii=False)}

Create a structured research report using ONLY the supplied evidence.

Include these sections:
1. Executive Summary
2. Key Applications
3. Benefits and Potential Impact
4. Challenges and Ethical Considerations
5. Research Trends and Gaps
6. Recommendations for Future Research
7. Limitations

Important rules:
- Do not invent statistics, study results, or citations.
- Do not claim that a source proves something unless its description supports it.
- Mention when evidence is insufficient.
- Use clear, professional language.
- Distinguish potential benefits from demonstrated outcomes.
- Do not provide medical advice.

Return the report in Markdown format.
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a careful academic research analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content.strip()


def generate_report(agent_data):
    """
    Generate AI-summarized Markdown and structured JSON reports.
    """

    os.makedirs("outputs", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    markdown_path = f"outputs/research_report_{timestamp}.md"
    json_path = f"outputs/research_report_{timestamp}.json"

    print("\n[REPORT] Generating AI research summary...")

    try:
        ai_summary = generate_ai_summary(agent_data)
        print("[REPORT SUCCESS] AI summary generated.")

    except Exception as error:
        print(f"[REPORT WARNING] AI summary failed: {error}")
        ai_summary = (
            "AI summary could not be generated. "
            "Please review the raw research findings below."
        )

    report_data = {
        **agent_data,
        "ai_summary": ai_summary
    }

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(
            report_data,
            file,
            indent=4,
            ensure_ascii=False,
            default=str
        )

    with open(markdown_path, "w", encoding="utf-8") as file:

        file.write("# Autonomous AI Research Report\n\n")

        file.write("## Research Goal\n\n")
        file.write(
            f"{agent_data.get('goal', 'Not available')}\n\n"
        )

        file.write("## Research Plan\n\n")

        for number, step in enumerate(
            agent_data.get("plan", []), start=1
        ):
            file.write(f"{number}. {step}\n")

        file.write("\n## AI-Generated Research Analysis\n\n")
        file.write(ai_summary + "\n\n")

        file.write("## Raw Research Findings\n\n")

        for number, item in enumerate(
            agent_data.get("results", []), start=1
        ):

            file.write(f"### Finding {number}\n\n")
            file.write(
                f"**Research step:** {item.get('step', '')}\n\n"
            )

            result = item.get("result", "")

            if isinstance(result, list):
                for entry in result:
                    if isinstance(entry, dict):
                        file.write(
                            f"- **{entry.get('title', 'Result')}**\n"
                        )
                        file.write(
                            f"  - Description: "
                            f"{entry.get('snippet', '')}\n"
                        )
                        file.write(
                            f"  - URL: {entry.get('url', '')}\n\n"
                        )

                    else:
                        file.write(f"- {entry}\n")

            elif isinstance(result, dict):
                file.write(
                    f"```json\n"
                    f"{json.dumps(result, indent=2, default=str)}\n"
                    f"```\n\n"
                )

            else:
                file.write(f"{result}\n\n")

        file.write("---\n")
        file.write(
            "*Report generated by Autonomous AI Research Agent.*\n"
        )

    return {
        "markdown_report": markdown_path,
        "json_report": json_path
    }
                