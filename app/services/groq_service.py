import os
import json
from groq import Groq
from dotenv import load_dotenv
from app.prompts.task_prompt import build_prompt

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_plan(task: str) -> dict:
    prompt = build_prompt(task)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",

        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON returned from model")
