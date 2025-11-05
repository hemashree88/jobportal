from rest_framework import generics
from .models import Job, Application
from .serializers import JobSerializer, ApplicationSerializer
from django.shortcuts import render, redirect
from django.http import HttpResponse

# ----- API Views -----
class JobListCreateAPI(generics.ListCreateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer

class ApplicationListCreateAPI(generics.ListCreateAPIView):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer


# ----- Template Views -----
def home(request):
    return render(request, 'home.html')

def job_list(request):
    jobs = Job.objects.all()
    if request.method == "POST":
        title = request.POST.get('title')
        company = request.POST.get('company')
        description = request.POST.get('description')
        location = request.POST.get('location')
        Job.objects.create(title=title, company=company, description=description, location=location)
    return render(request, 'job_list.html', {'jobs': jobs})

def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        resume = request.POST.get('resume')
        Application.objects.create(job=job, name=name, email=email, resume=resume)
        return HttpResponse("Application submitted successfully!")
    return render(request, 'apply.html', {'job': job})

def view_applicants(request):
    applications = Application.objects.all()
    return render(request, 'applicants.html', {'applications': applications})
