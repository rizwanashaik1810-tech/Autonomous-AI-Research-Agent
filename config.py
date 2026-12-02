import os
from dotenv import load_dotenv

load_dotenv()

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

MAX_PLAN_STEPS = int(
    os.getenv("MAX_PLAN_STEPS", "6")
)

MAX_SEARCH_RESULTS = int(
    os.getenv("MAX_SEARCH_RESULTS", "5")
)

MAX_TOOL_RETRIES = int(
    os.getenv("MAX_TOOL_RETRIES", "2")
)