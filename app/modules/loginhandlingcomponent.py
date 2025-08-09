import os
import csv
from fastapi import APIRouter, HTTPException
from datetime import datetime
from passlib.context import CryptContext
from typing import Optional
from agno.agent import Agent
from agno.team.team import Team
from agno.models.groq import Groq
from agno.tools.googlesearch import GoogleSearchTools
from dotenv import load_dotenv
load_dotenv()

from modules.APISchemaComponent import (
    UserLoginSchema, UserSignupSchema,
    UserLoginResponse, UserSignupResponse, UserSchema
)

# --- Import tracker event function and schema ---
from modules.tracker import send_tracker_event, TrackerEvent

# === Agent Definition ===

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def get_userprofile_agent():
    return Agent(
        name="User Profile Agent",
        role="Manage user registration, process resumes, and assess user skills based on past performance and uploaded documents.",
        model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
        instructions=[
            "You manage user profiles for a coding assessment platform.",
            "Your responsibilities include:",
            "- Registering new users and storing their basic details (name, email, etc).",
            "- Accepting uploaded resumes (as text) and extracting:",
            "    • Key skills (technologies, languages, frameworks, etc.)",
            "    • Key experiences (roles, companies, durations, responsibilities)",
            "    • Education history",
            "    • Certifications",
            "    • Languages spoken",
            "- Recording and summarizing user performance in coding tests or other activities.",
            "- Maintaining a 'profile + skill vector' for each user, combining resume and performance data.",
            "When processing a resume:",
            "- Use NLP to extract and summarize skills, experiences, education, certifications, and languages.",
            "- Skill extraction should be as granular as possible (e.g., Python, C++, TensorFlow, Azure).",
            "- Summarize key roles and experiences clearly.",
            "When assessing user skills:",
            "- Combine resume data and past performance metrics to infer a skills profile.",
            "- Present a comprehensive but concise summary of the user's expertise and areas for growth.",
            "When a new user registers, collect all relevant info and confirm registration.",
            "If a resume is uploaded, always extract and summarize relevant sections.",
            "If performance data is provided, update the skill vector and summarize the user's progress.",
            "Always return well-structured, clear, and actionable information suitable for a user dashboard or admin review.",
            "Do NOT generate or write a resume; only process and summarize user-provided data.",
            "Output should be JSON-serializable structures for easy integration in downstream systems.",
        ],
        add_datetime_to_instructions=True,
    )

def run_user_profile_agent(name: str, email: str, username: str, registration_date: str, resume_text: str, past_performance: Optional[str]):
    """Call the user profile agent with the given user info and return the output."""
    userprofile_agent = get_userprofile_agent()
    prompt = (
        f"Register a user whose registration information is as follows: "
        f"{{'name': '{name}', 'email': '{email}', 'username': '{username}', 'registration_date': '{registration_date}'}}\n"
        f"Extract and summarize the skills, experiences, education, certifications, and languages from the following resume text: {resume_text}\n"
        f"Update the user profile and skill vector with the following performance data, and summarize the user's strengths and areas for growth: {past_performance or ''}"
    )
    agent_response = userprofile_agent.run(prompt)
    try:
        # Try to access .content if available (Groq/OpenAI style)
        agent_output = agent_response.content
    except Exception:
        agent_output = str(agent_response)
    return agent_output

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

USERS_CSV = os.path.join(os.path.dirname(__file__), "../database/users.csv")

def read_users():
    users = []
    with open(USERS_CSV, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            users.append(row)
    return users

def write_users(users, fieldnames):
    with open(USERS_CSV, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for user in users:
            writer.writerow(user)

def get_next_user_id(users):
    if not users:
        return 1
    return max(int(u["UserID"]) for u in users) + 1

def get_now_date():
    return datetime.now().strftime("%Y-%m-%d")

def hash_password(password):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def username_exists(users, username):
    return any(u["Username"] == username for u in users)

def email_exists(users, email):
    return any(u["Email"] == email for u in users)

def get_user_by_username(users, username):
    for u in users:
        if u["Username"] == username:
            return u
    return None

@router.post("/login", response_model=UserLoginResponse)
def login(user: UserLoginSchema):
    users = read_users()
    user_row = get_user_by_username(users, user.username)
    if not user_row:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    if not verify_password(user.password, user_row["Password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    user_data = UserSchema(
        user_id=int(user_row["UserID"]),
        name=user_row["Name"],
        email=user_row["Email"],
        username=user_row["Username"],
        registration_date=user_row["RegistrationDate"],
        resume_text=user_row["ResumeText"],
        past_performance=user_row.get("PastPerformance"),
        skill_vector=user_row.get("SkillVector")
    )
    # Call agent to analyze user profile on login for dashboard
    agent_output = run_user_profile_agent(
        name=user_row["Name"],
        email=user_row["Email"],
        username=user_row["Username"],
        registration_date=user_row["RegistrationDate"],
        resume_text=user_row.get("ResumeText", ""),
        past_performance=user_row.get("PastPerformance", "")
    )
    print(f"agent ouput : {agent_output}")

    # --- TRACKING: Send login details to tracker ---
    try:
        send_tracker_event(
            TrackerEvent(
                user_id=user_row["UserID"],
                username=user_row["Username"],
                event_type="login",
                quiz_id="",
                quiz_result="",
                hackathon_id="",
                hackathon_result="",
                login_count=None,  # You can implement login count tracking if desired
                recommendation_api_hit_count=None,
                details={
                    "login_time": get_now_date(),
                    "email": user_row["Email"],
                }
            )
        )
    except Exception as e:
        print(f"Tracker event failed: {e}")

    return UserLoginResponse(success=True, message="Login successful", user=user_data, userprofile_agent_output=agent_output)

@router.post("/signup", response_model=UserSignupResponse)
def signup(user: UserSignupSchema):
    users = read_users()
    if username_exists(users, user.username):
        raise HTTPException(status_code=400, detail="Username already exists")
    if email_exists(users, user.email):
        raise HTTPException(status_code=400, detail="Email already exists")
    if user.password != user.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    user_id = get_next_user_id(users)
    hashed_pw = hash_password(user.password)
    registration_date = get_now_date()
    user_row = {
        "UserID": user_id,
        "Name": user.name,
        "Email": user.email,
        "Username": user.username,
        "Password": hashed_pw,
        "RegistrationDate": registration_date,
        "ResumeText": user.resume_text,
        "PastPerformance": user.past_performance or "",
        "SkillVector": user.skill_vector or ""
    }
    # If Password field doesn't exist in CSV, add it in header & all rows
    if users and "Password" not in users[0]:
        for u in users:
            u["Password"] = ""
    fieldnames = list(user_row.keys())
    users.append(user_row)
    write_users(users, fieldnames)
    user_data = UserSchema(
        user_id=user_id,
        name=user.name,
        email=user.email,
        username=user.username,
        registration_date=registration_date,
        resume_text=user.resume_text,
        past_performance=user.past_performance,
        skill_vector=user.skill_vector
    )
    # Call agent to analyze profile at signup
    agent_output = run_user_profile_agent(
        name=user.name,
        email=user.email,
        username=user.username,
        registration_date=registration_date,
        resume_text=user.resume_text,
        past_performance=user.past_performance
    )
    print(f"Agent output - {agent_output}")

    # --- TRACKING: Send signup details to tracker ---
    try:
        send_tracker_event(
            TrackerEvent(
                user_id=user_id,
                username=user.username,
                event_type="signup",
                quiz_id="",
                quiz_result="",
                hackathon_id="",
                hackathon_result="",
                login_count=None,
                recommendation_api_hit_count=None,
                details={
                    "signup_time": registration_date,
                    "email": user.email,
                }
            )
        )
    except Exception as e:
        print(f"Tracker event failed: {e}")

    return UserSignupResponse(
        success=True,
        message="Signup successful",
        user=user_data,
        userprofile_agent_output=agent_output
    )