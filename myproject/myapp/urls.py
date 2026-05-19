from django.urls import path
from .views import (
    index,
    home,
    story_create,
    generation_progress,
    generation_progress_state,
    generation_result_state,
)

urlpatterns = [
    path("", index, name="index"),
    path("home/", home, name="home"),
    path("create/", story_create, name="story_create"),
    path("create/progress/", generation_progress, name="generation_progress"),
    path("create/progress/state/", generation_progress_state, name="generation_progress_state"),
    path("create/progress/result/", generation_result_state, name="generation_result_state"),
]
