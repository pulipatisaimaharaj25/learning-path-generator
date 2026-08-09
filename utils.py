"""
utils.py
Core logic: takes a learning goal from the user and asks Gemini
to generate a structured, day-wise learning path.
"""

import google.generativeai as genai


def generate_learning_path(goal: str, api_key: str) -> str:
    """
    Generates a personalized learning path using Gemini AI.

    Args:
        goal: The user's learning goal, e.g. "I want to learn Python basics in 5 days"
        api_key: Gemini API key

    Returns:
        A markdown-formatted learning path (string)
    """
    if not api_key:
        return "⚠️ Please enter your Gemini API key in the sidebar first."

    if not goal or not goal.strip():
        return "⚠️ Please enter a learning goal."

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")

        prompt = f"""
You are an expert learning coach. A student has given you this goal:

"{goal}"

Create a clear, day-wise personalized learning path to achieve this goal.

Format your response in Markdown with:
- A short 1-2 line overview of the plan
- Day-by-day breakdown (## Day 1, ## Day 2, etc.)
- For each day: 2-4 bullet points of what to study/practice
- Suggest 1 free resource type per day (e.g. "YouTube tutorial", "official docs", "practice project")
- End with a short motivational note

Keep it practical, beginner-friendly, and realistic for the number of days mentioned
(if no number of days is mentioned, default to a 7-day plan).
"""

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"❌ Error generating learning path: {str(e)}\n\nCheck that your Gemini API key is correct and has quota available."
