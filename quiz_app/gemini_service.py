from groq import Groq
import json
import re
from django.conf import settings


def generate_quiz(topic: str, num_questions: int, difficulty: str) -> list:
    client = Groq(api_key=settings.GROQ_API_KEY)

    prompt = f"""Generate {num_questions} multiple choice quiz questions about "{topic}" 
at {difficulty} difficulty level.

Return ONLY a valid JSON array with no extra text, markdown, or explanation.
Each question object must have exactly these fields:
- "question": the question text
- "options": array of exactly 4 answer strings (labeled A, B, C, D inside the string)
- "answer": the correct option letter ("A", "B", "C", or "D")
- "explanation": brief explanation of why the answer is correct

Example format:
[
  {{
    "question": "What is the capital of France?",
    "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
    "answer": "C",
    "explanation": "Paris is the capital and largest city of France."
  }}
]

Now generate {num_questions} questions about "{topic}" at {difficulty} level:"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )

    raw = response.choices[0].message.content.strip()
    raw = raw.replace('```json', '').replace('```', '').strip()

    questions = json.loads(raw)
    return questions