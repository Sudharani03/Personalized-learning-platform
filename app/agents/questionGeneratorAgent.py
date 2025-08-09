from agno.agent import Agent
from agno.models.groq import Groq

import os

from dotenv import load_dotenv
load_dotenv()
 
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
 
class CodingQuestionTools:
    """
    A tool to generate coding questions for given topics and difficulty,
    with constraints, input/output formats, sample cases, and explanations.
    """
 
    def generate_question(self, topic: str, difficulty: str):
        """
        Generates a coding platform-style question.
 
        Args:
            topic (str): The topic of the question (e.g., 'loops', 'strings', 'arrays').
            difficulty (str): One of 'easy', 'medium', 'hard'.
 
        Returns:
            dict: {
                "question": ...,
                "input_format": ...,
                "constraints": ...,
                "output_format": ...,
                "sample_inputs_outputs": [...],
                "explanations": [...]
            }
        """
        # The actual logic will be delegated to the model in the agent's prompt.
        # This is just a semantic placeholder for compatibility with the agentic system.
        return {}
 
coding_question_agent = Agent(
    name="Coding Question Generator Agent",
    role="Generate coding platform-style programming questions based on topic and difficulty, including all required sections.",
    model=Groq(id="llama-3.3-70b-versatile", api_key=GROQ_API_KEY),
    tools=[CodingQuestionTools()],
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
        "",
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
        "",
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
        "",
        "When generating your own questions, always follow the above structure and level of detail.Include atleast 3 sample inputs and outputs, These serve as testcases."
        "STRICTLY Follow the above format that is mentioned in examples. DO NOT give solution format or solution in response.",
    ],
    add_datetime_to_instructions=True,
)
 
if __name__ == "__main__":
    # Example usage:
    # This would be replaced with actual agent orchestration logic in production.
    # For demonstration, calling the tool's method directly:
    # result = coding_question_agent.tools[0].generate_question(topic="arrays", difficulty="medium")
    response = coding_question_agent.run(
    "Generate a medium difficulty level coding question on python tuples.")
    print(response.content.strip())