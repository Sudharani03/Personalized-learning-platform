export const baseurl = "http://localhost:8000";

export const login = baseurl + "/auth/login";
export const signup = baseurl + "/auth/signup";

export const quiz = baseurl + "/quiz/assessment/generate";
export const quizAnswers = baseurl + "/quiz/assessment/answers/";

export const generateCodingQuestions =
  baseurl + "/CodingPlatform/coding-question/generate";

export const evaluateCodingSolutions =
  baseurl + "/CodingPlatform/coding-question/responseevaluation";

export const trackPerformance = baseurl + "/Tracker/tracker/history/";

export const recommendations =
  baseurl + "/Resource Recommendations/recommender/recommend";
