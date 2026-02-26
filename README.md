# 🧠 AI Quiz Generator

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-4.2+-green?style=flat-square&logo=django)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-orange?style=flat-square)
![AI](https://img.shields.io/badge/AI-Powered-purple?style=flat-square)

A full-stack AI-powered quiz generator built with **Django** and **Groq AI**. Enter any topic, choose your difficulty, and get a custom multiple-choice quiz generated instantly with explanations for every answer.

---

## ✨ Features

- ✅ AI-generated questions on **any topic**
- ✅ 3 difficulty levels — Easy, Medium, Hard
- ✅ Choose 3, 5, 7, or 10 questions
- ✅ Instant feedback with answer explanations
- ✅ Score summary with detailed results
- ✅ Beautiful responsive UI (Bootstrap 5)
- ✅ Fast responses powered by Groq (LLaMA 3.3 70B)

---

## ⚙️ Tech Stack

| Technology | Purpose |
|---|---|
| **Django 4.2** | Core web framework — routing, views, sessions |
| **Groq API** | AI backend — generates quiz questions |
| **LLaMA 3.3 70B** | Language model — understands topics and creates questions |
| **SQLite** | Database — stores session data |
| **Bootstrap 5** | Frontend UI — responsive and clean design |

---

## 🏗️ Architecture
```
Browser (Bootstrap 5 UI)
        ↕  HTTP POST (topic, difficulty, num_questions)
   Django Views (views.py)
        ↕  generate_quiz()
   Groq API (LLaMA 3.3 70B)
        ↕  returns JSON questions
   Django Session → Quiz Page → Results Page
```

**Key concept:** The user submits a topic via a form. Django sends a structured prompt to **Groq's LLaMA model**, which returns quiz questions as JSON. These are stored in the session and displayed as an interactive quiz with scoring.

---

## 🛠️ Local Setup

### Prerequisites
- Python 3.8+
- A free [Groq API Key](https://console.groq.com)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/quiz-generator.git
cd quiz-generator
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Get your FREE Groq API key**

Go to 👉 https://console.groq.com → Sign up → API Keys → Create API Key

**4. Add your API key**

Open `quiz_generator/settings.py` and set:
```python
GROQ_API_KEY = 'gsk_your_key_here'
```

**5. Run migrations**
```bash
python manage.py migrate
```

**6. Start the server**
```bash
python manage.py runserver
```

**7. Open in browser**
```
http://127.0.0.1:8000
```

---

## 📁 Project Structure
```
quiz_generator/
├── quiz_generator/
│   ├── settings.py       # Django settings + Groq API key config
│   └── urls.py           # Main URL patterns
│
├── quiz_app/
│   ├── views.py          # ⭐ Main logic — handles form, quiz, results
│   ├── gemini_service.py # ⭐ Groq AI integration — prompt & JSON parsing
│   ├── urls.py           # App URL patterns
│   └── templates/
│       └── quiz_app/
│           ├── home.html    # Topic input form
│           ├── quiz.html    # Quiz questions UI
│           └── result.html  # Score & explanations
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🔑 Key Files Explained

### `quiz_app/gemini_service.py`
The brain of the app:
- Connects to Groq API using LLaMA 3.3 70B
- Sends a structured prompt with topic, difficulty, and question count
- Parses the JSON response into quiz question objects

### `quiz_app/views.py`
Handles the full quiz flow:
- `home()` — renders the topic input form
- `generate()` — calls Groq API and stores questions in session
- `quiz()` — displays the questions
- `result()` — calculates score and shows detailed feedback

---

## 👨‍💻 Author

**Ankit Singh**
- GitHub: [@TheScratchCoder](https://github.com/TheScratchCoder)