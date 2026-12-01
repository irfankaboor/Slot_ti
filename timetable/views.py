
from django.shortcuts import render

def home(request):
    return render(request, 'timetable/timetable.html')

