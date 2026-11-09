from django.urls import path
from .views import home, JobListAPI, JobCreateAPI, UserTestAPI

urlpatterns = [
    path("", home, name="home"),
    path("api/jobs/", JobListAPI.as_view(), name="job-list"),
    path("api/jobs/create/", JobCreateAPI.as_view(), name="job_create"),
    path("api/users/", UserTestAPI.as_view(), name="user-test"),
]