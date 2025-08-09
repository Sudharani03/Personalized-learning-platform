import os
import json
import re
import uuid
from typing import List, Dict, Optional, Any
from fastapi import APIRouter, HTTPException
from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv

load_dotenv()
from modules.APISchemaComponent import (
    UserProfileInput, QuizRequest,
    AnswerKeyResponse, QuizResponse, QuizQuestion
)

# Import tracker event function and schema
from modules.tracker import send_tracker_event, TrackerEvent

# Directory for storing answer keys
QUIZ_ANSWER_DIR = "quiz_answer_keys"
os.makedirs(QUIZ_ANSWER_DIR, exist_ok=True)

def extract_json_from_string(s: str) -> dict:
    # Try JSON code block
    matches = re.findall(r"```json(.*?)```", s, re.DOTALL)
    if matches:
        json_text = matches[-1].strip()
        return json.loads(json_text)
    # Try generic code block
    matches = re.findall(r"```(.*?)```", s, re.DOTALL)
    if matches:
        json_text = matches[-1].strip()
        return json.loads(json_text)
    # Try just first '{'
    idx = s.find("{")
    if idx != -1:
        json_text = s[idx:]
        try:
            return json.loads(json_text)
        except Exception:
            pass
    raise ValueError("No JSON found in agent response.")

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

def get_assessment_agent():
    return Agent(
        name="Assessment Agent",
        role="Trigger quizzes, track proficiency scores, and dynamically adjust assessment difficulty for coding learners based on user profile (from the user profile agent) and real-time performance.",
        model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
        instructions=[
            "You are an adaptive assessment agent that receives the user's profile from a user profile agent.",
            "Your core responsibilities are:",
            "- Triggering quizzes/exercises for users, selecting topic and difficulty based on the user's profile and their proficiency and experience levels.",
            "- If a user is proficient in a topic (e.g., advanced Python), generate questions at the appropriate (e.g., advanced) level for that topic.",
            "- Always tailor question difficulty to the user's skill vector as given in their profile.",
            "- Each quiz should include metadata (user, topic, selected difficulty, number of questions), a list of quiz questions (multiple-choice by default), and a separate answer key (list of correct answers, matching the question index).",
            "- Always indicate the selected difficulty and briefly explain the rationale.",
            "- When recording quiz results, compare user responses to the answer key, update proficiency, and provide feedback.",
            "- Never hallucinate user details or proficiency. Always use the provided profile.",
            "- Output should always be JSON-serializable structures.",
            "- Never generate solutions, only the answer key for the quiz. Do not explain the answers unless specifically asked.",
            "- The answer key must be a list whose index matches the quiz questions.",
            "If no profile is provided, request it from the user profile agent.",
            "If only the profile is provided, suggest a quiz based on weak areas or requested topic.",
            "If both profile and quiz results are present, provide an updated proficiency summary and adaptive recommendations.",
            "Be ready to receive structured input from the user profile agent.",
            "Return ONLY a JSON object; do not include markdown, explanations or code blocks."
        ],
        add_datetime_to_instructions=True,
    )

router = APIRouter()

def save_answer_key(quiz_id: str, answer_key: list):
    path = os.path.join(QUIZ_ANSWER_DIR, f"{quiz_id}.txt")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(answer_key, f)

def load_answer_key(quiz_id: str) -> list:
    path = os.path.join(QUIZ_ANSWER_DIR, f"{quiz_id}.txt")
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def run_assessment_agent(user_profile: dict, topic: Optional[str], num_questions: int) -> dict:
    assessment_agent = get_assessment_agent()
    prompt = (
        f"You are to generate a quiz for the following user profile:\n{user_profile}\n"
        f"Topic: {topic or 'Auto-detect/weak area'}\n"
        f"Number of questions: {num_questions}\n"
        "Please generate the quiz in the format: "
        "{'metadata': {...}, 'questions': [{'question': ..., 'options': [...]}, ...], 'answer_key': [...], 'rationale': ...}"
    )
    response = assessment_agent.run(prompt)
    print("RAW agent response:", response)
    content = getattr(response, "content", str(response))
    try:
        data = extract_json_from_string(content)
    except Exception as e:
        print("JSON extraction/parsing failed:", e)
        raise HTTPException(status_code=500, detail="Assessment Agent failed to return a valid structure.")
    return data

# Modified QuizRequest to include username
from pydantic import BaseModel

class QuizRequestWithUsername(QuizRequest):
    username: str

@router.post("/assessment/generate", response_model=QuizResponse)
def generate_quiz(quiz_req: QuizRequestWithUsername):
    agent_data = run_assessment_agent(
        user_profile=quiz_req.user_profile.dict(),
        topic=quiz_req.topic,
        num_questions=quiz_req.num_questions or 5
    )
    print(f"Agent Data {agent_data}")

    quiz_id = str(uuid.uuid4())
    print(f"quiz id : {quiz_id}")

    # Store the answer key in a file
    save_answer_key(quiz_id, agent_data.get("answer_key", []))

    questions = [
        QuizQuestion(
            question=q.get("question", ""),
            options=q.get("options", [])
        )
        for q in agent_data.get("questions", [])
    ]
    print(f"questions : {questions}")

    resp = QuizResponse(
        quiz_id=quiz_id,
        metadata=agent_data.get("metadata", {}),
        questions=questions,
        rationale=agent_data.get("rationale", None)
    )
    print("API response about to return:", resp.json())

    # --- TRACKING: Send quiz details to tracker ---
    try:
        send_tracker_event(
            TrackerEvent(
                user_id="",  # If you have user_id, populate here, else leave blank
                username=quiz_req.username,
                event_type="quiz_generated",
                quiz_id=quiz_id,
                quiz_result="",
                hackathon_id="",
                hackathon_result="",
                login_count=None,
                recommendation_api_hit_count=None,
                details={
                    "metadata": agent_data.get("metadata", {}),
                    "topic": quiz_req.topic,
                    "num_questions": quiz_req.num_questions,
                    "questions": [q.get("question", "") for q in agent_data.get("questions", [])]
                }
            )
        )
    except Exception as e:
        print(f"Tracker event failed: {e}")

    return resp

@router.get("/assessment/answers/{quiz_id}", response_model=AnswerKeyResponse)
def display_answers(quiz_id: str):
    answer_key = load_answer_key(quiz_id)
    if answer_key is None:
        raise HTTPException(status_code=404, detail="Quiz not found or answer key expired.")
    return AnswerKeyResponse(quiz_id=quiz_id, answers=answer_key)