# 🧠 AI Quiz Generator
### Powered by Django + Google Gemini (Free)

---

## 🚀 Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Get Your FREE Gemini API Key
1. Go to: https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the key

### 3. Add Your API Key
Open `quiz_generator/settings.py` and replace:
```python
GEMINI_API_KEY = 'YOUR_GEMINI_API_KEY_HERE'
```
With your actual key:
```python
GEMINI_API_KEY = 'AIza...'
```

**OR** set it as an environment variable:
```bash
# Windows
set GEMINI_API_KEY=AIza...

# Mac/Linux
export GEMINI_API_KEY=AIza...
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Start the Server
```bash
python manage.py runserver
```

### 6. Open in Browser
Visit: **http://127.0.0.1:8000**

---

## ✨ Features
- 🤖 AI-generated questions on ANY topic
- 🎯 3 difficulty levels: Easy, Medium, Hard
- 📊 Choose 3, 5, 7, or 10 questions
- ✅ Instant feedback with explanations
- 📈 Score summary with detailed results
- 🎨 Beautiful, responsive UI

## 📁 Project Structure
```
quiz_generator/
├── manage.py
├── requirements.txt
├── quiz_generator/
│   ├── settings.py       ← Add your API key here
│   └── urls.py
└── quiz_app/
    ├── views.py           ← Main logic
    ├── gemini_service.py  ← Gemini API integration
    ├── urls.py
    └── templates/
        └── quiz_app/
            ├── home.html   ← Topic input form
            ├── quiz.html   ← Quiz questions
            └── result.html ← Score & explanations
```
