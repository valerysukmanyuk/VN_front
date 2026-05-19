from django.contrib import admin
from .models import StoryDraft


@admin.register(StoryDraft)
class StoryDraftAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'main_character_name',
        'genre',
        'tone',
        'time_period',
        'visual_style',
        'created_at',
    )
