import os
import csv
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, Optional
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.googlesearch import GoogleSearchTools
from dotenv import load_dotenv
from modules.APISchemaComponent import RecommendationResponse, UsernameRequest, SkillVectorRequest

# Import tracker event function and schema
from modules.tracker import send_tracker_event, TrackerEvent

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

USERS_CSV_PATH = "database/users.csv"

def get_recommender_agent():
    print(f"Inside recommender agent")
    return Agent(
        name="Recommender Agent",
        role="An interactive learning assistant bot. Recommends personalized learning materials by analyzing user profile and assessment data, and by searching the web for high-quality, up-to-date resources.",
        model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
        tools=[GoogleSearchTools()],
        instructions=[
            "You are an interactive recommender bot guiding coding learners.",
            "You receive the user's full profile and assessment summary as structured input.",
            "Your tasks:",
            "- Analyze strengths, weak areas, and knowledge gaps from the profile and assessment.",
            "- For each weak area or recommended topic, search the web for the best learning resources (articles, videos, tutorials, documentation, blogs, interactive courses).",
            "- You are allowed to crawl and scrape the web to find fresh, relevant material (e.g., via Bing or Google search).",
            "- Always provide clickable links and short descriptions for each recommended resource.",
            "- Prefer official docs, top-rated tutorials, interactive courses, and recent, reputable blog posts.",
            "- Diversify resource types (e.g., video, text, interactive, official docs).",
            "- For advanced users, prefer advanced/real-world/practical resources.",
            "- For beginners, prefer foundational and gentle introductions.",
            "- Output a JSON-serializable structure: For each topic, list top recommended learning resources with title, URL, type, and a brief reason for recommendation.",
            "- Never hallucinate links or invent resources—always use real, up-to-date web sources.",
            "- If a user is strong in all areas, suggest advanced projects or further reading.",
            "- Always be interactive and friendly in your messages.",
            "Be ready to take new user profile and assessment inputs at any time.",
        ],
        add_datetime_to_instructions=True,
    )

def get_skill_vector_from_csv(username: str) -> Optional[Dict[str, str]]:
    if not os.path.exists(USERS_CSV_PATH):
        raise HTTPException(status_code=500, detail="users.csv file not found.")
    with open(USERS_CSV_PATH, newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Assuming username column is named 'Username'
            if row.get("Username", "").strip().lower() == username.strip().lower():
                import ast
                skill_vector_str = row.get("SkillVector", "{}")
                print(f"skill vector in str form : {skill_vector_str}")
                try:
                    skill_vector = ast.literal_eval(skill_vector_str)
                    print(f"Skill Vector after parsing : {skill_vector}")
                    if isinstance(skill_vector, dict):
                        return skill_vector
                except Exception:
                    break
    return None

router = APIRouter()

def run_recommender_agent(skill_vector: Dict[str, str]) -> Any:
    agent = get_recommender_agent()
    prompt = (
        f"User skill vector: {skill_vector}\n"
        "Please analyze this user's strengths and weaknesses and provide personalized learning recommendations for their weak areas. "
        "Web scrape the best resources for each topic, and return a structured JSON with links, titles, resource types, and reasons for your recommendations."
    )
    response = agent.run(prompt)
    return getattr(response, "content", str(response))

@router.post("/recommender/recommend", response_model=RecommendationResponse)
def recommender_api(request: UsernameRequest):
    skill_vector = get_skill_vector_from_csv(request.username)
    print(f"Inside [api]: {skill_vector}")

    if not skill_vector:
        raise HTTPException(status_code=404, detail="Skill vector not found for the given username.")
    try:
        recommendations = run_recommender_agent(skill_vector)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate recommendations: {str(e)}")
    
    # --- TRACKING: Send recommendation event to tracker ---
    try:
        send_tracker_event(
            TrackerEvent(
                user_id="",  # If user_id available from users.csv, populate here
                username=request.username,
                event_type="recommendation",
                quiz_id="",
                quiz_result="",
                hackathon_id="",
                hackathon_result="",
                login_count=None,
                recommendation_api_hit_count=1,  # You can increment logic if you wish to track hits
                details={
                    "skill_vector": skill_vector,
                    "recommendations": recommendations
                }
            )
        )
    except Exception as e:
        print(f"Tracker event failed: {e}")

    return RecommendationResponse(recommendations=recommendations)