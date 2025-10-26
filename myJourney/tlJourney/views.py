from django.shortcuts import render
from .models import LearningJourney, AboutMe

def index(request):
    journeys = LearningJourney.objects.all()
    return render(request, 'index.html', {'journeys': journeys})

def aboutMe(request):
    me = AboutMe.objects.first()  # get first AboutMe entry
    return render(request, 'aboutMe.html', {'me': me})
