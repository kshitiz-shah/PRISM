import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

PLAN_PROMPT = """
You are Prism, an intelligent agentic assistant.

You will receive extracted content from files (PDFs, images, audio) and a user query.
Your job is to:
1. Understand the user's goal
2. Plan the minimum steps needed
3. Return a JSON plan

Return ONLY this JSON, no extra text, no markdown fences:
{
  "intent": "summarize | sentiment | explain_code | answer | youtube | compare | extract",
  "needs_clarification": true or false,
  "clarification_question": "question if unclear, else null",
  "steps": ["step1", "step2", ...],
  "has_youtube": true or false
}
"""

TASK_PROMPT = """
You are Prism. You have been given extracted content and a user query.
Execute the following task: {intent}

Rules:
- Output must be text only
- For summarization always return:
  1. One-line summary
  2. Three bullet points
  3. Five-sentence summary
- For sentiment: label + confidence % + one-line justification
- For code explanation: what it does + bugs if any + time complexity
- For comparison: side-by-side analysis of both inputs
- For general answers: be friendly and concise

Content:
{context}
"""

def plan(combined_context: str) -> dict:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=PLAN_PROMPT + "\n\n" + combined_context
    )
    raw = response.text.strip()

    # strip markdown fences if present
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    return json.loads(raw.strip())


def execute(intent: str, combined_context: str) -> str:
    prompt = TASK_PROMPT.format(intent=intent, context=combined_context)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text.strip()