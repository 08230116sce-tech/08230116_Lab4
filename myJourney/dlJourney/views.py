from django.shortcuts import render
from .models import AboutMe, LearningJourney


def index(request):
    journeys = LearningJourney.objects.all()
    return render(request, 'index.html', {'journeys': journeys})


def about_me(request):
    my_info = AboutMe.objects.first()
    # Template in this app is named `aboutMe.html` — render that file
    return render(request, 'aboutMe.html', {'my_info': my_info})
