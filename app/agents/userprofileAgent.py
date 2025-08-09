from agno.agent import Agent
from agno.models.groq import Groq

import os

from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class UserProfileTools:
    """
    A tool to manage user profiles, assess skills, and process resumes.
    """

    def register_user(self, registration_data: dict):
        """
        Stores user registration data.

        Args:
            registration_data (dict): Basic user info (name, email, etc).

        Returns:
            dict: Confirmation and user profile summary.
        """
        return {}

    def upload_resume(self, resume_text: str):
        """
        Processes and summarizes an uploaded resume.

        Args:
            resume_text (str): The raw text of the resume.

        Returns:
            dict: {
                "summary": ...,
                "extracted_skills": [...],
                "key_experiences": [...],
                "education": ...,
                "languages": [...],
                "certifications": [...],
            }
        """
        return {}

    def record_performance(self, user_id: str, performance_data: dict):
        """
        Records and updates user performance (e.g., coding test results).

        Args:
            user_id (str): Unique user identifier.
            performance_data (dict): Performance metrics.

        Returns:
            dict: Updated user skill vector and performance summary.
        """
        return {}

    def get_user_profile(self, user_id: str):
        """
        Retrieves the complete user profile, including skills, experience, and performance.

        Args:
            user_id (str): Unique user identifier.

        Returns:
            dict: Comprehensive user profile and skill assessment.
        """
        return {}

userprofile_agent = Agent(
    name="User Profile Agent",
    role="Manage user registration, process resumes, and assess user skills based on past performance and uploaded documents.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    tools=[UserProfileTools()],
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


if __name__ == "__main__":
    # Example usage:
    # This would be replaced with actual agent orchestration logic in production.
    # For demonstration, calling the tool's method directly:
    registration = {
        "name": "Alice Smith",
        "email": "alice@example.com",
        "username": "alice123",
        "location": "San Francisco, CA"
    }
    resume_text = """
    Alice Smith
    Senior Software Engineer at TechCorp (2019-2024)
    Skills: Python, Java, AWS, Docker, Leadership
    Projects: Led migration to cloud; Developed microservices architecture
    Education: B.Sc Computer Science, Stanford University
    Certifications: AWS Certified Solutions Architect
    Languages: English, Spanish
    """
    performance_data = {
        "problems_solved": 120,
        "average_score": 85,
        "recent_topics": ["graphs", "dynamic programming"],
        "weak_areas": ["greedy algorithms"]
    }
    
    # registration = {}
    # resume_text = """" """
    # performance_data = {}
    
    profile_prompt = "Summarize the user profile based on the following data:\n"
    if registration:
        profile_prompt += f"Registration Info:\n{registration}\n"
    else:
        profile_prompt += "Registration Info: Not provided\n"

    if resume_text.strip():
        profile_prompt += f"Extract and summarize the skills, experiences, education, certifications, and languages from the following Resume Text:\n{resume_text}\n"
    else:
        profile_prompt += "Resume Text: Not provided\n"

    if performance_data:
        profile_prompt += f"Update the user profile and skill vector with the following performance data, and summarize the user's strengths and areas for growth. The Performance Data:\n{performance_data}\n"
    else:
        profile_prompt += "Performance Data: Not provided\n"

    profile_prompt += (
        "Instructions: "
        "If only registration is present, display the registration details and clearly state that the profile is incomplete, requesting the user to upload their resume and performance data. "
        "If registration and resume are present, indicate that performance data is missing and request it. "
        "If registration and performance data are present, indicate that resume is missing and request it. "
        "If all are present, provide a comprehensive summary."
        "Retrieve and summarize the complete profile, including registration data, resume summary, extracted skills, and past coding performance."
        "Present the skill vector and areas for growth.If Profile is provided then only do it ."
        "Do NOT hallucinate missing data or give examples."
    )

    response = userprofile_agent.run(profile_prompt)
    print("User Profile:", response.content.strip())
    
    