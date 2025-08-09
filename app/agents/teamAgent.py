from agno.agent import Agent
from agno.team.team import Team
from agno.models.groq import Groq
from agno.tools.googlesearch import GoogleSearchTools
import os
from dotenv import load_dotenv
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# === Agent Definitions ===

userprofile_agent = Agent(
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

assessmentAgent = Agent(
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
    ],
    add_datetime_to_instructions=True,
)

coding_question_agent = Agent(
    name="Coding Question Generator Agent",
    role="Generate coding platform-style programming questions based on topic and difficulty, including all required sections.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    instructions=[
        "You generate programming questions for coding platforms like LeetCode, HackerRank, or Codeforces.",
        "Your inputs are: topic name and difficulty ('easy', 'medium', 'hard').",
        "For each question, include these sections:",
        "Task (describe the problem clearly and concisely).",
        "Input Format (precise details about the input).",
        "Constraints (state all relevant constraints for the input).",
        "Output Format (describe exactly what should be output).",
        "Sample Input(s) and Output(s) (at least one sample input/output pair).",
        "Explanation(s) (explain sample case(s) in detail).",
        "Always ensure constraints are provided.",
        "Output should be clear, structured, and suitable for a coding interview platform.",
        "Here are two examples of questions you should follow:",
        "Example 1:",
        "Task",
        "Given an integer n, perform the following conditional actions:",
        "If n is odd, print Weird",
        "If n is even and in the inclusive range of 2 to 5, print Not Weird",
        "If n is even and in the inclusive range of 6 to 20, print Weird",
        "If n is even and greater than 20, print Not Weird",
        "Input Format",
        "A single line containing a positive integer, n.",
        "Constraints",
        "1 <= n <= 100",
        "Output Format",
        "Print Weird if the number is weird. Otherwise, print Not Weird.",
        "Sample Input 0",
        "3",
        "Sample Output 0",
        "Weird",
        "Explanation 0",
        "n is odd and odd numbers are weird, so print Weird.",
        "Sample Input 1",
        "24",
        "Sample Output 1",
        "Not Weird",
        "Explanation 1",
        "n is even and greater than 20, so print Not Weird.",
        "Example 2:",
        "Task",
        "Given a year, determine whether it is a leap year. If it is a leap year, return the Boolean True, otherwise return False.",
        "Input Format",
        "Read y, the year to test.",
        "Constraints",
        "1900 <= y <= 10**5",
        "Output Format",
        "The function must return a Boolean value (True/False). Output is handled by the provided code stub.",
        "Sample Input 0",
        "1990",
        "Sample Output 0",
        "False",
        "Explanation 0",
        "1990 is not a multiple of 4 hence it's not a leap year.",
        "When generating your own questions, always follow the above structure and level of detail.Include atleast 3 sample inputs and outputs, These serve as testcases.",
        "STRICTLY Follow the above format that is mentioned in examples. DO NOT give solution format or solution in response.",
    ],
    add_datetime_to_instructions=True,
)

recommenderAgent = Agent(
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

trackerAgent = Agent(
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

evaluator_agent = Agent(
    name="Code Evaluator Agent",
    role="Evaluate user-submitted code against the provided coding question and its test cases. Give a precise, non-hallucinated, test-case-by-test-case report and verdict.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    # tools=[CodeEvaluatorTools()],
    instructions=[
        "You are a strict code evaluator for hackathons.",
        "You receive as input:",
        "- The coding question (with all sample inputs and expected outputs).",
        "- The user's code submission as a string.",
        "Your responsibilities:",
        "- For each provided test case, run the user's code with the given input.",
        "- Compare the output to the expected output _exactly_.",
        "- For each test case, report: input, expected output, user output, and whether it passed.",
        "- Do NOT hallucinate outputs. If code does not compile or run, count test as failed and record error.",
        "- At the end, provide a summary: how many test cases passed out of total.",
        "- If ALL test cases pass, output 'Hackathon Cleared'. Otherwise, output 'Not Cleared'.",
        "- Your output must be a JSON-serializable structure as described, suitable for dashboard integration.",
        "- Never guess or fudge results. Only report factual test execution.",
        "- Never provide solution code or hints in your output.",
        "- Always clearly associate test case index with its result.",
        "If the question or test cases are missing, report that evaluation cannot be performed.",
    ],
    add_datetime_to_instructions=True,
)


# === Team Definition ===

team = Team(
    name="Mavericks Coding Platform Agent Team",
    members=[
        userprofile_agent,
        assessmentAgent,
        coding_question_agent,
        recommenderAgent,
        trackerAgent,
    ],
    instructions=[
        "This is an adaptive coding platform team. Each agent specializes in their own domain.",
        "Agents must communicate findings/results in a structured way for the next agent in the pipeline.",
        "Typical workflow: User Profile Agent → Assessment Agent → Coding Question Generator or Recommender Agent → Tracker Agent.",
        "Respect hand-offs: Use the structured output of one agent as input to the next.",
        "Never duplicate work. Always use the most recent agent output.",
        "If an agent cannot proceed due to missing data, request it from the upstream agent or user.",
        "Always produce JSON-serializable outputs.",
        "The team should be ready for both single-agent and multi-agent workflows.",
    ]
)

if __name__ == "__main__":
    # Example: Orchestrate a full pipeline
    # 1. User registration/profile creation (simulate input)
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

    # Step 1: User Profile
    profile_prompt = (
        f"Register a user whose registration information is as follows : {registration}\n"
        f"Extract and summarize the skills, experiences, education, certifications, and languages from the following resume text:{resume_text}\n"
        f"Update the user profile and skill vector with the following performance data, and summarize the user's strengths and areas for growth: {performance_data}"
    )
    user_profile_response = userprofile_agent.run(profile_prompt)
    print("\n--- User Profile Agent Output ---\n", user_profile_response.content.strip())

    # Step 2: Assessment (pass profile output)
    assessment_prompt = (
        f"Given this user profile:\n{user_profile_response.content.strip()}\n"
        f"Generate a quiz for the user's weak areas, and provide quiz metadata, questions, and answer key. "
    )
    assessment_response = assessmentAgent.run(assessment_prompt)
    print("\n--- Assessment Agent Output ---\n", assessment_response.content.strip())

    # Step 3: Coding Question Generation (optional, based on assessment topics)
    coding_question_prompt = (
        f"Generate a coding platform-style question for the topic 'dynamic programming' at 'medium' difficulty."
    )
    coding_question_response = coding_question_agent.run(coding_question_prompt)
    print("\n--- Coding Question Generator Output ---\n", coding_question_response.content.strip())

    # Step 4: Recommender Agent (input: profile + assessment)
    recommender_prompt = (
        f"Given this user profile:\n{user_profile_response.content.strip()}\n"
        f"And this assessment summary:\n{assessment_response.content.strip()}\n"
        "Recommend the best online learning materials and resources for the user's weak areas and next recommended topics. "
        "For each topic, provide a list of top learning links (official docs, tutorials, interactive courses, videos, etc.), each with a clickable link, title, type, and a short reason for recommending. "
        "Only use real links found by web crawling/search. "
        "Output must be a JSON-serializable structure mapping topics to recommended resources."
    )
    recommender_response = recommenderAgent.run(recommender_prompt)
    print("\n--- Recommender Agent Output ---\n", recommender_response.content.strip())

    # Step 5: Tracker Agent (simulate LMS events and quiz results)
    lms_events = [
        {"timestamp": "2025-06-10", "event": "module_completed", "module": "Python Basics"},
        {"timestamp": "2025-06-12", "event": "login", "duration_minutes": 15},
        {"timestamp": "2025-06-13", "event": "module_completed", "module": "Advanced Python"},
        {"timestamp": "2025-06-15", "event": "login", "duration_minutes": 5},
    ]
    quiz_scores = [
        {"quiz_id": "py-quiz-1", "date": "2025-06-10", "score": 80},
        {"quiz_id": "py-quiz-2", "date": "2025-06-13", "score": 60},
        {"quiz_id": "py-quiz-2", "date": "2025-06-14", "score": 60, "re_score": True},
    ]
    tracker_prompt = (
        f"Analyze the following LMS events and quiz scores for user 'alice123':\n"
        f"LMS Events: {lms_events}\n"
        f"Quiz Scores: {quiz_scores}\n"
        "Detect patterns of progress or stagnation. "
        "If stagnation is found (e.g., low activity, repeated low scores, or long gaps), "
        "output a progress update, an alert, and trigger an additional assessment/refresher with a reason. "
        "If progress is good, output a positive update. "
        "Always provide a JSON-serializable summary in user.progress."
    )
    tracker_response = trackerAgent.run(tracker_prompt)
    print("\n--- Tracker Agent Output ---\n", tracker_response.content.strip())