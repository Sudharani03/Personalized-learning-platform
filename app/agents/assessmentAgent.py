from agno.agent import Agent
from agno.models.groq import Groq

import os
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class AssessmentTools:
    """
    A tool to trigger quizzes/exercises, track proficiency scores, and dynamically adjust assessment difficulty.
    """

    def trigger_quiz(self, user_profile: dict, topic: str = None):
        """
        Triggers a quiz or exercise for the user, using their profile to select topic and difficulty.

        Args:
            user_profile (dict): Full user profile, including proficiency levels.
            topic (str): Optional quiz topic.

        Returns:
            dict: Contains quiz metadata, questions, selected difficulty, and answer key.
        """
        return {}

    def record_quiz_result(self, user_id: str, quiz_id: str, responses: dict, answer_key: list):
        """
        Records user responses, compares with correct answers, and updates proficiency scores.

        Args:
            user_id (str): Unique user identifier.
            quiz_id (str): Quiz identifier.
            responses (dict): User responses, keyed by question index.
            answer_key (list): List of correct answers.

        Returns:
            dict: Updated scores, next recommended difficulty, feedback, and detailed results.
        """
        return {}

    def get_proficiency_scores(self, user_id: str):
        """
        Retrieves the user's proficiency scores across competencies.

        Args:
            user_id (str): Unique user identifier.

        Returns:
            dict: Proficiency scores and summary.
        """
        return {}

    def adjust_difficulty(self, user_profile: dict, last_performance: dict, topic: str):
        """
        Dynamically adjusts quiz/exercise difficulty based on recent performance and user profile.

        Args:
            user_profile (dict): User profile and history.
            last_performance (dict): Most recent quiz or exercise result.
            topic (str): Topic for the next quiz.

        Returns:
            dict: Recommended next difficulty and rationale.
        """
        return {}

assessmentAgent = Agent(
    name="Assessment Agent",
    role="Trigger quizzes, track proficiency scores, and dynamically adjust assessment difficulty for coding learners based on user profile (from the user profile agent) and real-time performance.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    tools=[AssessmentTools()],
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
        "- The answer key must be a list whose index matches the quiz questions."
        "If no profile is provided, request it from the user profile agent.",
        "If only the profile is provided, suggest a quiz based on weak areas or requested topic.",
        "If both profile and quiz results are present, provide an updated proficiency summary and adaptive recommendations.",
        "Be ready to receive structured input from the user profile agent.",
    ],
    add_datetime_to_instructions=True,
)


if __name__ == "__main__":
    # Example: Simulated input from User Profile Agent
    user_profile = {
        "name": "Alice Smith",
        "email": "alice@example.com",
        "username": "alice123",
        "proficiency": {
            "python_basic": "strong",
            "python_advanced": "proficient",
            "algorithms": "intermediate",
            "data_structures": "intermediate",
            "sql": "beginner"
        },
        "weak_areas": ["sql"],
        "strong_areas": ["python_advanced"],
        "preferred_topics": ["python_advanced"]
    }

    topic = "python_advanced"

    quiz_prompt = (
        f"Given the following user profile from the user profile agent:\n{user_profile}\n"
        f"Generate a coding quiz for user '{user_profile['username']}' on the topic '{topic}'.\n"
        "The quiz difficulty should match their proficiency (proficient/advanced).\n"
        "Return:\n"
        "- quiz metadata (user, topic, selected difficulty, number of questions),\n"
        "- a list of 10 multiple-choice questions,\n"
        "- and a list of correct answers (answer key) such that the answer at each index matches the question at the same index.\n"
        "Also briefly explain the rationale for the chosen difficulty."
    )

    response = assessmentAgent.run(quiz_prompt)
    print("Quiz and Answer Key:", response.content.strip())