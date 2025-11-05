from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('jobs/', views.job_list, name='job_list'),
    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),
    path('applicants/', views.view_applicants, name='view_applicants'),

    # API Endpoints
    path('api/jobs/', views.JobListCreateAPI.as_view(), name='api_jobs'),
    path('api/applications/', views.ApplicationListCreateAPI.as_view(), name='api_applications'),
]
