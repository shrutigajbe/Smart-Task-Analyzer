from django.urls import path
from .views import AnalyzeTasksView, SuggestTasks

urlpatterns = [
    path('analyze/', AnalyzeTasksView.as_view(), name='analyze-tasks'),
    path('suggest/', SuggestTasks.as_view(), name='suggest-tasks'),
]