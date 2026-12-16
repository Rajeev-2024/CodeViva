from django.http import HttpResponse
from django.shortcuts import render
from .models import Snippet
from .llm import ask_questions, check_answer

def home(request):
    code = ""
    questions = ""
    feedback = ""
    if request.method == "POST":
        code = request.POST.get("code")
        if "answer" in request.POST:
            questions = request.POST.get("questions")
            answer = request.POST.get("answer")
            feedback = check_answer(code, questions, answer)
        else:
            Snippet.objects.create(code=code)
            questions = ask_questions(code)
    return render(request, 'viva/home.html', {'code': code, 'questions': questions, 'feedback': feedback})

def about(request):
    return HttpResponse(f"You opened {request.path} using {request.method}")