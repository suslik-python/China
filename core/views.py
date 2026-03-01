from django.shortcuts import render
from .forms import QuizForm
from .models import Result

CORRECT = {
    'q1':'12','q2':'dict','q3':'class My:','q4':'0-4','q5':'==',
    'q6':'6','q7':'Добавляет','q8':'()','q9':'Прерывает цикл','q10':'Анонимная функция',
    'q11':'str','q12':'import','q13':'[]','q14':'Ничего','q15':'len(a)'
}


def quiz_view(request):
    message = ""
    score = None

    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            score = 0
            name = form.cleaned_data['name']

            for key, value in CORRECT.items():
                if form.cleaned_data.get(key) == value:
                    score += 1

            Result.objects.create(name=name, score=score)
            message = f"🎉 Результат: {score} из 15"
    else:
        form = QuizForm()

    leaders = Result.objects.order_by('-score','created_at')[:10]

    return render(request, 'index.html', {
        'form': form,
        'message': message,
        'leaders': leaders
    })