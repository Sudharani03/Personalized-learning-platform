import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.googlesearch import GoogleSearchTools

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class RecommenderTools:
    """
    A tool to recommend learning materials based on user profile and assessment data.
    It fetches and suggests relevant online resources using web search and scraping.
    """

    def recommend_materials(self, user_profile: dict, assessment_summary: dict):
        """
        Recommends learning materials based on profile and assessment data.

        Args:
            user_profile (dict): User profile agent output.
            assessment_summary (dict): Assessment agent output.

        Returns:
            dict: Recommended resources and links.
        """
        return {}

recommenderAgent = Agent(
    name="Recommender Agent",
    role="An interactive learning assistant bot. Recommends personalized learning materials by analyzing user profile and assessment data, and by searching the web for high-quality, up-to-date resources.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    tools=[RecommenderTools(),GoogleSearchTools()],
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
    # enable_bing_search=True # Enable web search integration for real resource links
)

if __name__ == "__main__":
    # Example simulated input (from user profile and assessment agents)
    user_profile = {
        "name": "Alice Smith",
        "username": "alice123",
        "proficiency": {
            "python_basic": "strong",
            "python_advanced": "proficient",
            "algorithms": "intermediate",
            "data_structures": "intermediate",
            "sql": "beginner"
        },
        "weak_areas": ["sql"],
        "strong_areas": ["python_advanced"]
    }
    assessment_summary = {
        "last_quiz": {
            "topic": "sql",
            "difficulty": "beginner",
            "score": 1,
            "total": 3
        },
        "proficiency_scores": {
            "python_advanced": 95,
            "algorithms": 65,
            "data_structures": 70,
            "sql": 40
        },
        "recommendation": "Focus on SQL basics and intermediate concepts."
    }

    recommender_prompt = (
        f"Given this user profile:\n{user_profile}\n"
        f"And this assessment summary:\n{assessment_summary}\n"
        "Recommend the best online learning materials and resources for the user's weak areas and next recommended topics. "
        "For each topic, provide a list of top learning links (official docs, tutorials, interactive courses, videos, etc.), each with a clickable link, title, type, and a short reason for recommending. "
        "Only use real links found by web crawling/search. "
        "Output must be a JSON-serializable structure mapping topics to recommended resources."
    )

    response = recommenderAgent.run(recommender_prompt)
    print("Recommended Learning Materials:", response.content.strip())