[Readme.md](https://github.com/user-attachments/files/36197842/Readme.md)
# 🧠 AI Quiz Generator

An interactive multiple-choice quiz generator built with **Streamlit** and the **Groq Python SDK**. Enter any topic, pick a difficulty level and question count, and take an auto-graded quiz with explanations powered by Groq's free-tier LLMs.

## Features

- **Topic-Based Quiz Generation:** Generate 2 to 10 multiple-choice questions on any subject.
- **Adjustable Difficulty:** Choose between **Easy**, **Medium**, and **Hard**.
- **Free-Tier Groq Models:** Switch between `llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, and `openai/gpt-oss-20b`.
- **Structured JSON Output:** Uses Groq's JSON mode (`response_format={"type": "json_object"}`) for reliable question parsing.
- **Instant Grading & Explanations:** Scores your submission immediately and shows explanations for each answer.

## Project Structure

```text
ai-quiz-generator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Optional environment variable template
└── README.md           # Project documentation
