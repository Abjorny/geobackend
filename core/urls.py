from django.urls import path
from .views import RegisterView, MyReportsView, ReportCreateView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('my-reports/', MyReportsView.as_view()),
    path('reports/', ReportCreateView.as_view()),
]