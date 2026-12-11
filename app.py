import json
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="AI Quiz Generator", page_icon="🧠", layout="centered")
st.title("🧠 AI Quiz Generator")
st.caption("Generate interactive multiple-choice quizzes powered by Groq")

# Sidebar configuration
with st.sidebar:
    st.header("Settings")
    api_key = os.getenv("GROQ_API_KEY") or st.text_input(
        "Groq API Key",
        type="password",
        help="Get a free API key from console.groq.com",
    )
    model = st.selectbox(
        "Free-Tier Model",
        options=[
            "openai/gpt-oss-20b",
            "llama-3.1-8b-instant",
            "llama-3.3-70b-versatile",
        ],
        index=0,
    )
    difficulty = st.select_slider(
        "Difficulty",
        options=["Easy", "Medium", "Hard"],
        value="Medium",
    )
    num_questions = st.slider("Number of Questions", min_value=2, max_value=10, value=5)


def generate_quiz(client: Groq, topic: str, level: str, count: int, model_name: str) -> list[dict]:
    prompt = f"""Create {count} {level.lower()} multiple-choice questions about: "{topic}".

Return ONLY a valid JSON object matching this exact schema:
{{
  "questions": [
    {{
      "question": "Question text",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": "Exact text of the correct option",
      "explanation": "Brief 1-2 sentence explanation"
    }}
  ]
}}
"""
    response = client.chat.completions.create(
        model=model_name,
        temperature=0.4,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": "You are a precise quiz generator that outputs strictly valid JSON.",
            },
            {"role": "user", "content": prompt},
        ],
    )
    raw_content = response.choices[0].message.content or "{}"
    data = json.loads(raw_content)
    questions = data.get("questions", [])
    if not isinstance(questions, list) or not questions:
        raise ValueError("Model returned no questions.")
    return questions


# Session state to preserve quiz and score across reruns
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "submitted" not in st.session_state:
    st.session_state.submitted = False

topic = st.text_input("Enter a quiz topic", placeholder="e.g., Python decorators, World War II, SQL joins")

if st.button("Generate Quiz", type="primary"):
    if not api_key:
        st.error("Please enter your `GROQ_API_KEY` in the sidebar or set it in your environment.")
    elif not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Generating your quiz..."):
            try:
                client = Groq(api_key=api_key)
                st.session_state.quiz = generate_quiz(
                    client=client,
                    topic=topic.strip(),
                    level=difficulty,
                    count=num_questions,
                    model_name=model,
                )
                st.session_state.submitted = False
            except Exception as exc:
                st.error(f"Could not generate quiz: {exc}")

if st.session_state.quiz:
    st.divider()
    user_answers = {}

    for idx, item in enumerate(st.session_state.quiz):
        q_text = item.get("question", f"Question {idx + 1}")
        options = item.get("options", [])
        st.subheader(f"Q{idx + 1}. {q_text}")
        user_answers[idx] = st.radio(
            label=f"Select an answer for Q{idx + 1}",
            options=options,
            key=f"q_{idx}",
            label_visibility="collapsed",
        )

    if st.button("Submit Quiz"):
        st.session_state.submitted = True

    if st.session_state.submitted:
        score = 0
        st.divider()
        st.header("Results")
        for idx, item in enumerate(st.session_state.quiz):
            correct = item.get("answer", "")
            explanation = item.get("explanation", "")
            chosen = user_answers.get(idx)
            if chosen == correct:
                score += 1
                st.success(f"Q{idx + 1}: Correct! ({correct})")
            else:
                st.error(f"Q{idx + 1}: Incorrect. Your answer: `{chosen}` | Correct answer: `{correct}`")
            if explanation:
                st.caption(f"Explanation: {explanation}")

        st.metric("Final Score", f"{score} / {len(st.session_state.quiz)}")
