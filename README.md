# Personalized-Coding-Platform


## 🚀 Overview

**Personalized Coding Platform** is an intelligent, AI-powered learning management and coding assessment system designed to help learners master programming, prepare for interviews, and upskill for the tech industry. Whether you're a beginner or an advanced coder,This platform adapts to your learning journey—offering personalized quizzes, coding challenges, hackathons, and resource recommendations, all tracked by a smart progress and analytics engine.

---

## 🎯 Key Features

- **Personalized Assessments**  
  - Adaptive quizzes based on your strengths, weaknesses, and progress.
  - Automatic difficulty adjustment using AI-powered skill profiling.

- **AI-Driven Code Challenges & Hackathons**  
  - LeetCode/HackerRank-style coding questions generated for any topic or difficulty.
  - Automated code evaluation with instant feedback and dashboard results.
  - Real-world hackathons with pass/fail verdicts and detailed analytics.

- **Progress & History Tracking**  
  - Central tracker agent records every key user action: quizzes, logins, code submissions, recommendations, and more.
  - Visual dashboards for users and admins showing growth, areas for improvement, and event timelines.

- **Smart Recommendations**  
  - Personalized learning resources (articles, videos, docs) powered by AI and live web search.
  - Suggestions adapt to your current skill vector and recent activity.

- **User Profile & Resume Analysis**  
  - Automatic skill extraction from resumes and performance data.
  - Skill vectors and user profiles for targeted learning and career planning.

- **Admin Analytics**  
  - CSV-based logging of all user events for easy export, audit, and business insights.
  - API endpoints for fetching user progress history.

---

## 🛠️ Technology Stack

- **Backend:** Python, FastAPI
- **AI Models:** Groq Llama-3, custom prompt engineering
- **Authentication:** Secure password hashing, registration & login APIs
- **Integrations:** Google/Bing Search for recommendations

---

## ⚡ Quick Start

1. **Clone the repo and install requirements:**
    ```bash
    git clone https://github.com/Sudharani03/Personalized-learning-platform.git
    cd app
    python -m venv myenv
    myenv\Scripts\activate
    pip install -r requirements.txt
    ```

2. **Setup environment variables:**
    - Create a `.env` file with your `GROQ_API_KEY` and other secrets as needed.

3. **Run the API server:**
    ```bash
    uvicorn app.main:app --reload
    ```
    or simply execute below command in terminal 
    --> python main.py

4. **Use the API endpoints:**
    - `/signup` — Register a new user
    - `/login` — Authenticate and fetch profile/skill vector
    - `/assessment/generate` — Get a personalized quiz
    - `/coding-question/generate` — Get a coding challenge
    - `/coding-question/responseevaluation` — Submit code for evaluation
    - `/recommender/recommend` — Get resource recommendations
    - `/tracker/history/{username}` — View a user's event history (admin/dashboard)

---

## 📊 Tracker & Analytics

All user activities are logged to `tracker.csv` for comprehensive history and analytics.  
This enables:
- Progress dashboards
- Event-based notifications (e.g., quiz due, hackathon failed)
- Easy export for business or research use

---

## 💡 What More ? 

- **Plug in new AI models:** Swap out Groq/OpenAI models as needed for quiz, code, or recommendation agents.
- **Add new event types:** Track any user or system action by triggering the tracker agent.
- **Build custom dashboards:** Use the API to power user/admin UIs or analytics tools.

---

**Personalized Coding Platform — Code. Learn. Succeed.**