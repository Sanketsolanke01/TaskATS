# Create your views here.

from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_http_methods

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Job, Candidate, Application, Notification
from .serializers import *
from .utils import calculate_score


@api_view(['POST'])
def create_job(request):
    serializer = JobSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['POST'])
def apply_job(request):
    job_id = request.data.get('job_id')
    name = request.data.get('name')
    email = request.data.get('email')
    skills = request.data.get('skills')

    job = Job.objects.get(id=job_id)

    candidate = Candidate.objects.create(
        name=name,
        email=email,
        skills=skills
    )

    score = calculate_score(job.skills_required, skills)

    application = Application.objects.create(
        job=job,
        candidate=candidate,
        score=score
    )

    # Create Notification
    Notification.objects.create(
        message=f"{name} applied for {job.title} with score {score}%"
    )

    return Response({
        "message": "Application submitted",
        "score": score
    })


@api_view(['GET'])
def get_candidates(request, job_id):
    applications = Application.objects.filter(job_id=job_id).order_by('-score')
    serializer = ApplicationSerializer(applications, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_notifications(request):
    notifications = Notification.objects.all().order_by('-created_at')
    serializer = NotificationSerializer(notifications, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def mark_read(request, id):
    notif = Notification.objects.get(id=id)
    notif.is_read = True
    notif.save()
    return Response({"message": "Marked as read"})


# Template Views (Frontend)

def home(request):
    stats = {
        'jobs_count': Job.objects.count(),
        'applications_count': Application.objects.count(),
        'notifications_count': Notification.objects.count(),
    }
    return render(request, 'home.html', {'stats': stats})


def jobs_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs_list.html', {'jobs': jobs})


def job_create_page(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        skills = request.POST.get('skills_required')
        Job.objects.create(title=title, skills_required=skills)
        return redirect('/jobs/')
    return render(request, 'job_create.html')


def apply_page(request):
    job_id = request.GET.get('job_id')
    job = None
    if job_id:
        job = get_object_or_404(Job, id=job_id)
    
    if request.method == 'POST':
        job_id = request.POST.get('job_id')
        name = request.POST.get('name')
        email = request.POST.get('email')
        skills = request.POST.get('skills')
        
        job = Job.objects.get(id=job_id)
        candidate = Candidate.objects.create(name=name, email=email, skills=skills)
        score = calculate_score(job.skills_required, skills)
        Application.objects.create(job=job, candidate=candidate, score=score)
        Notification.objects.create(message=f"{name} applied for {job.title} with score {score}%")
        
        return redirect('/jobs/')
    
    return render(request, 'apply.html', {'job': job, 'job_id': job_id})


def candidates_page(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    candidates = Application.objects.filter(job_id=job_id).order_by('-score')
    return render(request, 'candidates.html', {'job': job, 'candidates': candidates})


def notifications_page(request):
    if request.method == 'POST':
        notif_id = request.POST.get('notif_id')
        notif = Notification.objects.get(id=notif_id)
        notif.is_read = True
        notif.save()
        return redirect('/notifications/')
    
    notifications = Notification.objects.all().order_by('-created_at')
    return render(request, 'notifications.html', {'notifications': notifications})
