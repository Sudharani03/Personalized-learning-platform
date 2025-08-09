import os
import csv
import datetime
from typing import Dict, Any, Optional, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TRACKER_CSV_PATH = "tracker.csv"

# --- Tracker Agent setup ---
def get_tracker_agent():
    return Agent(
        name="Tracker Agent",
        role="Monitor user progress in the LMS by analyzing API events and quiz scores, updating user.progress, and triggering alerts or refreshers on stagnation.",
        model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
        instructions=[
            "You are a tracker agent for a Learning Management System (LMS).",
            "Input: LMS API events (module completions, login frequency, time spent, etc.) and quiz re-scores.",
            "Process:",
            "- Analyze event and score patterns to detect user progress or stagnation.",
            "- Apply reasoning: Look for completion streaks, irregular activity, repeated failures, or long inactivity.",
            "- Output: Structured progress updates and actionable alerts in user.progress.",
            "- If stagnation or regression is detected, trigger additional assessments or refreshers with a clear reason.",
            "- Always explain the rationale behind any alert or triggered assessment.",
            "Output format: JSON-serializable progress updates and alerts, suitable for user dashboards and notifications.",
            "Never hallucinate activity or progress; only use the provided events and scores.",
        ],
        add_datetime_to_instructions=True,
    )

# --- Pydantic Schema ---
class TrackerEvent(BaseModel):
    user_id: str
    username: str
    event_type: str  # e.g., 'quiz_completed', 'hackathon', 'login', etc.
    quiz_id: Optional[str] = None
    quiz_result: Optional[str] = None
    hackathon_id: Optional[str] = None
    hackathon_result: Optional[str] = None
    login_count: Optional[int] = None
    recommendation_api_hit_count: Optional[int] = None
    timestamp: Optional[str] = None
    details: Optional[Dict[str, Any]] = None  # any additional event info

class TrackerCSVEvent(TrackerEvent):
    # For CSV compatibility, all fields are strings
    pass

class TrackerHistoryResponse(BaseModel):
    history: List[Dict[str, Any]]

# --- CSV Utilities ---
def init_tracker_csv():
    if not os.path.exists(TRACKER_CSV_PATH):
        with open(TRACKER_CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "user_id", "username", "event_type", "quiz_id", "quiz_result",
                "hackathon_id", "hackathon_result", "login_count", "recommendation_api_hit_count",
                "timestamp", "details"
            ])

def append_tracker_csv(event: TrackerEvent):
    init_tracker_csv()
    with open(TRACKER_CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            event.user_id,
            event.username,
            event.event_type,
            event.quiz_id or "",
            event.quiz_result or "",
            event.hackathon_id or "",
            event.hackathon_result or "",
            event.login_count or "",
            event.recommendation_api_hit_count or "",
            event.timestamp or datetime.datetime.utcnow().isoformat(),
            str(event.details) if event.details else ""
        ])

def fetch_user_tracker_history(username: str) -> List[Dict[str, Any]]:
    init_tracker_csv()
    history = []
    with open(TRACKER_CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames
        for row in reader:
            # Only include rows where all headers are present and not None
            if row.get("username", "").strip().lower() == username.strip().lower():
                clean_row = {k: ("" if v is None else v) for k, v in row.items() if k in header}
                if len(clean_row) == len(header):
                    history.append(clean_row)
    return history

# --- Tracker Agent Event Function ---
def send_tracker_event(event: TrackerEvent) -> Any:
    # Store in CSV
    append_tracker_csv(event)
    # Call tracker agent for progress analysis
    agent = get_tracker_agent()
    prompt = (
        f"Received LMS event: {event.dict()}\n"
        "Analyze this event and update user progress, trigger alerts if needed, and return JSON-serializable dashboard updates."
    )
    response = agent.run(prompt)
    return getattr(response, "content", str(response))

# --- FastAPI Router for Admin/Tracking ---
router = APIRouter()

@router.get("/tracker/history/{username}", response_model=TrackerHistoryResponse)
def get_user_tracker_history(username: str):
    history = fetch_user_tracker_history(username)
    if not history:
        raise HTTPException(status_code=404, detail="No tracking history found for this user.")
    return TrackerHistoryResponse(history=history)

# --- Usage: Call send_tracker_event(event) after any important user action from any API ---
# Example:
# send_tracker_event(TrackerEvent(user_id="123", username="Sudharani03", event_type="quiz_completed", quiz_id="q1", quiz_result="8/10"))