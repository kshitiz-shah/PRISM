from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from input_processor import process_inputs
from agent import plan, execute
from tools.youtube_fetcher import get_transcript

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "Prism is running"}

@app.post("/chat")
async def chat(
    query: str = Form(""),
    files: List[UploadFile] = File(default=[])
):
    # Step 1 — extract all inputs
    processed = await process_inputs(files, query)
    combined = processed["combined_context"]
    trace = []

    # Step 2 — plan
    trace.append("Analyzing inputs and detecting intent...")
    agent_plan = plan(combined)

    # Step 3 — clarification needed?
    if agent_plan.get("needs_clarification"):
        return {
            "needs_clarification": True,
            "clarification_question": agent_plan["clarification_question"],
            "plan_trace": trace,
            "extracted_text": processed["extracted"]
        }

    trace.append(f"Intent detected: {agent_plan['intent']}")
    for step in agent_plan.get("steps", []):
        trace.append(step)

    # Step 4 — fetch YouTube if needed
    if agent_plan.get("has_youtube") and processed["youtube_urls"]:
        url = processed["youtube_urls"][0]
        trace.append(f"Fetching YouTube transcript from: {url}")
        yt_text = get_transcript(url)
        combined += f"\n[YOUTUBE TRANSCRIPT]\n{yt_text}\n"

    # Step 5 — execute
    trace.append("Executing task...")
    result = execute(agent_plan["intent"], combined)

    return {
        "needs_clarification": False,
        "result": result,
        "plan_trace": trace,
        "extracted_text": processed["extracted"],
        "intent": agent_plan["intent"]
    }