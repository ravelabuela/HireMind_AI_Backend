from django.urls import path
from .views import ApplyJobView, CreateJobView, JobListView, MyJobsView, UpdateJobView, DeleteJobView

from .views import (
    CreateJobView,
    JobListView,
    ApplyJobView,
    MyApplicationsView,
    MyJobsView,
    UpdateJobView,
    DeleteJobView,
)

urlpatterns = [

    path('create/', CreateJobView.as_view()),

    path('', JobListView.as_view()),

    path('apply/<int:job_id>/', ApplyJobView.as_view()),

    path('my-applications/', MyApplicationsView.as_view()),

    path('my-jobs/', MyJobsView.as_view()),

    path('update/<int:job_id>/', UpdateJobView.as_view()),

    path('delete/<int:job_id>/', DeleteJobView.as_view()),
]