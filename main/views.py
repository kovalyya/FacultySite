# main/views.py
from django.shortcuts import render, get_object_or_404
from .models import HomePageContent, Program, Department

def home(request):
    try:
        content = HomePageContent.objects.first()
        if content:
            text = content.text
        else:
            text = "Текст головної сторінки ще не налаштовано."
    except HomePageContent.DoesNotExist:
        text = "Текст головної сторінки ще не налаштовано."

    context = {'home_page_text': text}
    return render(request, 'main/home.html', context)

def programs_list(request):
    programs = Program.objects.all()
    return render(request, 'main/programs_list.html', {'programs': programs})

def program_detail(request, pk):
    program = get_object_or_404(Program, pk=pk)
    return render(request, 'main/program_detail.html', {'program': program})

def departments_list(request):
    departments = Department.objects.all()
    return render(request, 'main/departments_list.html', {'departments': departments})

def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)
    return render(request, 'main/department_detail.html', {'department': department})

def contacts(request):
    """Відображає сторінку з контактною інформацією."""
    return render(request, 'main/contacts.html')

def info_quality(request):
    """Сторінка 'Якість навчання'"""
    return render(request, 'main/info_quality.html', {'title': 'Якість навчання'})

def info_it_coop(request):
    """Сторінка 'Тісна співпраця з IT індустрією'"""
    return render(request, 'main/info_it_coop.html', {'title': 'Тісна співпраця з IT індустрією'})