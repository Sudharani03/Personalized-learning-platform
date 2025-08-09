import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

class CodeEvaluatorTools:
    """
    Tool to evaluate user's submitted code against question and test cases.
    """

    def evaluate_code(self, question: dict, user_code: str):
        """
        Evaluate the user's code for the provided question and test cases.

        Args:
            question (dict): The question object, including test cases (sample_inputs_outputs).
            user_code (str): The code submitted by the user.

        Returns:
            dict: {
                "num_cases": int,
                "num_passed": int,
                "pass_fail_details": [ {"input":..., "expected_output":..., "user_output":..., "passed":...}, ... ],
                "result": "Hackathon Cleared" or "Not Cleared"
            }
        """
        return {}

evaluator_agent = Agent(
    name="Code Evaluator Agent",
    role="Evaluate user-submitted code against the provided coding question and its test cases. Give a precise, non-hallucinated, test-case-by-test-case report and verdict.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    tools=[CodeEvaluatorTools()],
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


if __name__ == "__main__":
    # Example: Simulate a question and code submission
    question = {
        "question": "Given a tuple of integers, return the sum of its even elements.",
        "input_format": "A tuple of integers.",
        "constraints": "1 <= length of tuple <= 1000; Each integer is between -10^6 and 10^6",
        "output_format": "An integer, the sum of even numbers in the tuple.",
        "sample_inputs_outputs": [
            {"input": "(1, 2, 3, 4)", "output": "6"},
            {"input": "(10, 11, 13, 17)", "output": "10"},
            {"input": "(2, 4, 6, 8)", "output": "20"},
        ],
        "explanations": [
            "First sample: 2+4=6",
            "Second: 10 is the only even",
            "Third: all numbers are even"
        ]
    }

    user_code = """
def sum_even(tpl):
    return sum(x for x in tpl if x % 2 == 0)
tpl = eval(input())
print(sum_even(tpl))
"""

    # The agent prompt should include both question and user code
    prompt = (
        f"Question object:\n{question}\n"
        f"User code:\n{user_code}\n"
        "Evaluate the code for each test case in 'sample_inputs_outputs'. "
        "Return a JSON dict with test case results, pass/fail for each, and verdict as described."
    )

    response = evaluator_agent.run(prompt)
    print(response.content.strip())