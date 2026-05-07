"""
URL configuration for ats project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Frontend Template Routes
    path('', views.home, name='home'),
    path('jobs/', views.jobs_list, name='jobs_list'),
    path('job/create/', views.job_create_page, name='job_create_page'),
    path('apply/', views.apply_page, name='apply_page'),
    path('candidates/<int:job_id>/', views.candidates_page, name='candidates_page'),
    path('notifications/', views.notifications_page, name='notifications_page'),
    
    # REST API Endpoints
    path('api/job/create/', views.create_job),
    path('api/apply/', views.apply_job),
    path('api/candidates/<int:job_id>/', views.get_candidates),
    path('api/notifications/', views.get_notifications),
    path('api/notifications/read/<int:id>/', views.mark_read),
]
