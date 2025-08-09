from pydantic import BaseModel, EmailStr, Field
from typing import List, Dict, Optional, Any

class UserSignupSchema(BaseModel):
    name: str = Field(..., example="John Doe")
    email: EmailStr = Field(..., example="john.doe@example.com")
    username: str = Field(..., example="johndoe")
    password: str = Field(..., min_length=6, example="strongpassword")
    confirm_password: str = Field(..., min_length=6, example="strongpassword")
    resume_text: str = Field(..., example="Resume content here.")
    past_performance: Optional[str] = Field(None, example="{'problems_solved': 10, 'avg_score': 80}")
    skill_vector: Optional[str] = Field(None, example="{'Python': 'intermediate', 'SQL': 'beginner'}")

class UserLoginSchema(BaseModel):
    username: str = Field(..., example="johndoe")
    password: str = Field(..., min_length=6, example="strongpassword")

class UserSchema(BaseModel):
    user_id: int
    name: str
    email: EmailStr
    username: str
    registration_date: str
    resume_text: str
    past_performance: Optional[str]
    skill_vector: Optional[str]

class UserLoginResponse(BaseModel):
    success: bool
    message: str
    user: Optional[UserSchema] = None
    userprofile_agent_output: Optional[str] = None

class UserSignupResponse(BaseModel):
    success: bool
    message: str
    user: Optional[UserSchema] = None
    userprofile_agent_output: Optional[str] = None
    
class UserProfileInput(BaseModel):
    user_id: int
    name: str
    email: str
    username: str
    registration_date: str
    resume_text: Optional[str] = ""
    past_performance: Optional[str] = ""
    skill_vector: Optional[str] = ""

class QuizRequest(BaseModel):
    user_profile: UserProfileInput
    topic: Optional[str] = None
    num_questions: Optional[int] = 5

class QuizQuestion(BaseModel):
    question: str
    options: List[str]

class QuizResponse(BaseModel):
    quiz_id: str
    metadata: Dict[str, Any]
    questions: List[QuizQuestion]
    rationale: Optional[str] = None
    
class AnswerKeyResponse(BaseModel):
    quiz_id: str
    answers: List[str]
       
class CodingQuestionRequest(BaseModel):
    topic: str
    difficulty: str  # 'easy', 'medium', 'hard'

class CodingQuestionResponse(BaseModel):
    question_id: str
    question: str  # The complete formatted question as generated

class CodeEvaluationRequest(BaseModel):
    question_id: str
    user_code: str

class CodeEvaluationResponse(BaseModel):
    result: Any  # The evaluator agent's output (JSON structure)
    
# Pydantic model for the API request
class SkillVectorRequest(BaseModel):
    skill_vector: Dict[str, str]  # Example: {"Python": "intermediate", "SQL": "beginner"}

# Pydantic model for the API response
class RecommendationResponse(BaseModel):
    recommendations: Any  # Agent's full output structure
    
class UsernameRequest(BaseModel):
    username: str