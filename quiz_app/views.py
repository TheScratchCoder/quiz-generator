from django.shortcuts import render, redirect
from django.contrib import messages
from .gemini_service import generate_quiz


def home(request):
    """Landing page with quiz generation form."""
    return render(request, 'quiz_app/home.html')


def generate(request):
    """Handle form submission and generate quiz via Gemini."""
    if request.method != 'POST':
        return redirect('home')

    topic = request.POST.get('topic', '').strip()
    num_questions = int(request.POST.get('num_questions', 5))
    difficulty = request.POST.get('difficulty', 'Medium')

    if not topic:
        messages.error(request, 'Please enter a topic.')
        return redirect('home')

    try:
        questions = generate_quiz(topic, num_questions, difficulty)
        # Store in session
        request.session['questions'] = questions
        request.session['topic'] = topic
        request.session['difficulty'] = difficulty
        return redirect('quiz')
    except Exception as e:
        messages.error(request, f'Error generating quiz: {str(e)}. Please check your API key and try again.')
        return redirect('home')


def quiz(request):
    """Display the quiz questions."""
    questions = request.session.get('questions')
    topic = request.session.get('topic', 'Unknown')
    difficulty = request.session.get('difficulty', 'Medium')

    if not questions:
        return redirect('home')

    # Enumerate questions for template
    numbered_questions = list(enumerate(questions, start=1))
    return render(request, 'quiz_app/quiz.html', {
        'questions': numbered_questions,
        'topic': topic,
        'difficulty': difficulty,
        'total': len(questions),
    })


def result(request):
    """Handle quiz submission and show results."""
    if request.method != 'POST':
        return redirect('home')

    questions = request.session.get('questions', [])
    if not questions:
        return redirect('home')

    score = 0
    results = []

    for i, q in enumerate(questions, start=1):
        user_answer = request.POST.get(f'q{i}', '')
        correct = q['answer']
        is_correct = user_answer.upper() == correct.upper()
        if is_correct:
            score += 1
        results.append({
            'number': i,
            'question': q['question'],
            'options': q['options'],
            'user_answer': user_answer,
            'correct_answer': correct,
            'is_correct': is_correct,
            'explanation': q.get('explanation', ''),
        })

    total = len(questions)
    percentage = round((score / total) * 100) if total > 0 else 0

    if percentage >= 80:
        grade = '🏆 Excellent!'
        grade_color = 'success'
    elif percentage >= 60:
        grade = '👍 Good Job!'
        grade_color = 'primary'
    elif percentage >= 40:
        grade = '📚 Keep Studying!'
        grade_color = 'warning'
    else:
        grade = '💪 Keep Practicing!'
        grade_color = 'danger'

    return render(request, 'quiz_app/result.html', {
        'results': results,
        'score': score,
        'total': total,
        'percentage': percentage,
        'grade': grade,
        'grade_color': grade_color,
        'topic': request.session.get('topic', ''),
        'difficulty': request.session.get('difficulty', ''),
    })
