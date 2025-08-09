import os
import json
import re
import uuid
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Any
from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from modules.APISchemaComponent import CodeEvaluationResponse, CodeEvaluationRequest, CodingQuestionResponse, CodingQuestionRequest

# Import tracker event function and schema
from modules.tracker import send_tracker_event, TrackerEvent

load_dotenv()

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

CODING_QUESTION_DIR = "coding_questions"
os.makedirs(CODING_QUESTION_DIR, exist_ok=True)

# ---------------------- AGENT DEFINITIONS -----------------------

def get_coding_question_agent():
    return Agent(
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

def get_code_evaluator_agent():
    return Agent(
        name="Code Evaluator Agent",
        role="Evaluate user-submitted code against the provided coding question and its test cases. Give a precise, non-hallucinated, test-case-by-test-case report and verdict.",
        model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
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

# ---------------------- FILE STORAGE UTILS ----------------------

def save_coding_question(question_id: str, question_content: str):
    path = os.path.join(CODING_QUESTION_DIR, f"{question_id}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(question_content)

def load_coding_question(question_id: str) -> Optional[str]:
    path = os.path.join(CODING_QUESTION_DIR, f"{question_id}.txt")
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# ---------------------- FASTAPI ROUTER/APIS ----------------------

router = APIRouter()

def generate_coding_question(topic: str, difficulty: str) -> str:
    agent = get_coding_question_agent()
    prompt = (
        f"Generate a coding platform style programming question on the topic: '{topic}' "
        f"with difficulty: '{difficulty}'. "
        "Follow the provided structure and examples strictly, include all required sections, at least 3 sample inputs/outputs, and do NOT give any solution."
    )
    response = agent.run(prompt)
    content = getattr(response, "content", str(response))
    return content

@router.post("/coding-question/generate", response_model=CodingQuestionResponse)
def coding_question_api(request: CodingQuestionRequest):
    try:
        question = generate_coding_question(request.topic, request.difficulty)
        question_id = str(uuid.uuid4())
        save_coding_question(question_id, question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate coding question: {str(e)}")
    return CodingQuestionResponse(question_id=question_id, question=question)

def evaluate_user_code(question_text: str, user_code: str) -> Any:
    agent = get_code_evaluator_agent()
    prompt = (
        "You are given the following coding question and user code submission. "
        "Evaluate strictly as per your instructions.\n\n"
        f"CODING QUESTION:\n{question_text}\n\n"
        f"USER CODE SUBMISSION:\n{user_code}\n"
    )
    response = agent.run(prompt)
    return getattr(response, "content", str(response))

# Extend CodeEvaluationRequest to include username for tracking
class CodeEvaluationRequestWithUsername(CodeEvaluationRequest):
    username: str

@router.post("/coding-question/responseevaluation", response_model=CodeEvaluationResponse)
def response_evaluation_api(request: CodeEvaluationRequestWithUsername):
    question_text = load_coding_question(request.question_id)
    if not question_text:
        raise HTTPException(status_code=404, detail="Question not found for the given ID.")
    try:
        eval_result = evaluate_user_code(question_text, request.user_code)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Evaluation failed: {str(e)}")

    # --- TRACKING: Send hackathon details to tracker ---
    try:
        hackathon_result = None
        # Parse result for Hackathon Cleared or Not
        # eval_result is a JSON string, try to parse
        try:
            result_json = eval_result if isinstance(eval_result, dict) else json.loads(eval_result)
        except Exception:
            result_json = {}

        # Find summary verdict if present in result_json
        if isinstance(result_json, dict) and "summary" in result_json:
            hackathon_result = result_json.get("summary")
        elif isinstance(result_json, str):
            # Look for verdict string
            if "Hackathon Cleared" in result_json:
                hackathon_result = "Hackathon Cleared"
            elif "Not Cleared" in result_json:
                hackathon_result = "Not Cleared"

        send_tracker_event(
            TrackerEvent(
                user_id="",  # Fill if available
                username=request.username,
                event_type="hackathon_evaluated",
                quiz_id="",
                quiz_result="",
                hackathon_id=request.question_id,
                hackathon_result=hackathon_result if hackathon_result else "",
                login_count=None,
                recommendation_api_hit_count=None,
                details={
                    "question_id": request.question_id,
                    "evaluation": result_json
                }
            )
        )
    except Exception as e:
        print(f"Tracker event failed: {e}")

    return CodeEvaluationResponse(result=eval_result)