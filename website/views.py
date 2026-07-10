from django.shortcuts import render
from .models import Project, About, Skill,Resume
from .forms import ContactForm

def home(request):
    projects = Project.objects.all().order_by('-created_at')

    return render(
        request,
        'website/home.html',
        {
            'projects': projects
        }
    )


def about(request):

    about = About.objects.first()

    return render(
        request,
        'website/about.html',
        {
            'about': about
        }
    )


def skills(request):

    skills = Skill.objects.all()

    return render(
        request,
        'website/skills.html',
        {
            'skills': skills
        }
    )


def projects(request):
    projects = Project.objects.all().order_by('-created_at')

    return render(
        request,
        'website/projects.html',
        {
            'projects': projects
        }
    )


def resume(request):

    resume = Resume.objects.first()

    return render(
        request,
        'website/resume.html',
        {
            'resume': resume
        }
    )


def contact(request):

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            form.save()

            return render(
                request,
                'website/contact.html',
                {
                    'form': ContactForm(),
                    'success': True
                }
            )


    else:

        form = ContactForm()


    return render(
        request,
        'website/contact.html',
        {
            'form': form
        }
    )