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
```

## Prerequisites
- Python 3.9 or higher

- A free Groq API key from console.groq.com

## Installation
1. Clone or create the project folder:

```python
mkdir ai-quiz-generator
cd ai-quiz-generator
```

2. Create and activate a virtual environment (recommended):


```python
python -m venv .venv
# Linux / macOS:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate
```

3. Install dependencies:

```python
pip install -r requirements.txt
```

# Configuration
## Option 1 — Environment variable / .env file:
- Create a .env file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

## Option 2 — In the UI:
- Leave GROQ_API_KEY unset and paste your key directly into the sidebar password field when running the app.

# Usage
1. Start the Streamlit server:

```python
streamlit run app.py
```

2. Open the local URL shown in your terminal (typically http://localhost:8501).

3. Select a model, difficulty, and number of questions in the sidebar.

4. Type a topic (e.g., Python decorators, World War II, SQL joins) and click Generate Quiz.

5. Select your answers and click Submit Quiz to view your score and explanations.

# Troubleshooting
- Rate limit or model errors: Free-tier quotas and supported model IDs on Groq can change over time. Check active models and rate limits in your Groq Console.
- JSON parsing errors: If a model occasionally produces malformed output, retry generation or switch to llama-3.3-70b-versatile in the sidebar.





