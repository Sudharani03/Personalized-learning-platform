import uvicorn
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

# Import routers from your API components
from modules.loginhandlingcomponent import router as login_router
from modules.assessmenthandlingcomponent import router as assessment_router
from modules.codingquestiongenerator import router as coding_question_router
from modules.recommender import router as recommender_router
from modules.tracker import router as tracker_router

# Create the FastAPI application
app = FastAPI(
    title="Mavericks Coding Platform API",
    description="API backend for coding platform - Authentication, User Profile, and More",
    version="1.0"
)

# CORS settings (adjust origins in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add routers
app.include_router(login_router, prefix="/auth", tags=["Authentication"])
app.include_router(assessment_router, prefix="/quiz", tags=["Quiz"])
app.include_router(coding_question_router, prefix="/CodingPlatform", tags=["CodingPlatform"])
app.include_router(recommender_router,prefix="/Resource Recommendations", tags=["Resources"])
app.include_router(tracker_router,prefix="/Tracker", tags=["Performance Tracker"])

# You can include more routers for other components as you build them:
# from anothercomponent import router as another_router
# app.include_router(another_router, prefix="/another", tags=["Another"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
