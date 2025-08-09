import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class TrackerTools:
    """
    Tools for analyzing LMS events, quiz scores, and generating user progress updates and alerts.
    """

    def analyze_progress(self, lms_events: list, quiz_scores: list):
        """
        Analyze LMS events and quiz scores to detect progress or stagnation.

        Args:
            lms_events (list): List of LMS API event objects (e.g., module completions, time spent, login frequency).
            quiz_scores (list): List of quiz score objects or re-score events.

        Returns:
            dict: Progress updates, stagnation alerts, suggested actions.
        """
        return {}

    def trigger_assessment(self, user_id: str, reason: str):
        """
        Optionally trigger additional assessments or refreshers for a user.

        Args:
            user_id (str): Unique user identifier.
            reason (str): Reason for triggering the assessment.

        Returns:
            dict: Details of the triggered assessment or refresher.
        """
        return {}

trackerAgent = Agent(
    name="Tracker Agent",
    role="Monitor user progress in the LMS by analyzing API events and quiz scores, updating user.progress, and triggering alerts or refreshers on stagnation.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    tools=[TrackerTools()],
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

if __name__ == "__main__":
    # Example input data
    lms_events = [
        {"timestamp": "2025-06-10", "event": "module_completed", "module": "Python Basics"},
        {"timestamp": "2025-06-12", "event": "login", "duration_minutes": 15},
        {"timestamp": "2025-06-13", "event": "module_completed", "module": "Advanced Python"},
        {"timestamp": "2025-06-15", "event": "login", "duration_minutes": 5},
        # Stagnation: no activity for multiple days
    ]
    quiz_scores = [
        {"quiz_id": "py-quiz-1", "date": "2025-06-10", "score": 80},
        {"quiz_id": "py-quiz-2", "date": "2025-06-13", "score": 60},
        {"quiz_id": "py-quiz-2", "date": "2025-06-14", "score": 60, "re_score": True}, # no improvement
    ]
    user_id = "alice123"

    # Agent prompt
    tracker_prompt = (
        f"Analyze the following LMS events and quiz scores for user '{user_id}':\n"
        f"LMS Events: {lms_events}\n"
        f"Quiz Scores: {quiz_scores}\n"
        "Detect patterns of progress or stagnation. "
        "If stagnation is found (e.g., low activity, repeated low scores, or long gaps), "
        "output a progress update, an alert, and trigger an additional assessment/refresher with a reason. "
        "If progress is good, output a positive update. "
        "Always provide a JSON-serializable summary in user.progress."
    )

    response = trackerAgent.run(tracker_prompt)
    print("Progress Update and Alerts:", response.content.strip())