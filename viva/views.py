from django.shortcuts import render
from django.http import HttpResponse
from .models import Snippet
from .llm import ask_questions, check_answer

def home(request):
    code = ""
    questions = ""
    feedback = ""
    if request.method == "POST":
        code = request.POST.get("code")
        if "more" in request.POST:
            questions = ask_questions(code, request.POST.get("questions"))
        elif "answer" in request.POST:
            questions = request.POST.get("questions")
            feedback = check_answer(code, questions, request.POST.get("answer"))
        else:
            Snippet.objects.create(code=code)
            questions = ask_questions(code)
    return render(request, 'viva/home.html', {'code': code, 'questions': questions, 'feedback': feedback})

def about(request):
    return HttpResponse("CodeViva,paste ur code here and practice interview.")