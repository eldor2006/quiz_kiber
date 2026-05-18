import random

from django.shortcuts import render
from .models import Question


def quiz_view(request):

    questions = list(Question.objects.all())

    random.shuffle(questions)

    for question in questions:

        choices = list(question.choices.all())

        random.shuffle(choices)

        question.shuffled_choices = choices

    score = 0
    submitted = False

    if request.method == 'POST':

        submitted = True

        for question in questions:

            selected = request.POST.get(str(question.id))

            if selected:

                choice = question.choices.get(id=selected)

                if choice.is_correct:
                    score += 1

    return render(request, 'quiz.html', {
        'questions': questions,
        'score': score,
        'submitted': submitted,
    })