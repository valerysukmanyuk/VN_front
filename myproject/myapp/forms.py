from django import forms
from .models import StoryDraft


class StoryDraftForm(forms.ModelForm):
    class Meta:
        model = StoryDraft
        fields = [
            'time_period',
            'genre',
            'tone',
            'main_character_name',
            'main_character_description',
            'secondary_characters',
            'antagonist_name',
            'plot_setup',
            'plot_branches',
            'player_choices',
            'climax',
            'resolution',
            'visual_style',
        ]
        widgets = {
            'genre': forms.Select(attrs={'class': 'story-form__select'}),
            'tone': forms.Select(attrs={'class': 'story-form__select'}),
            'main_character_name': forms.TextInput(attrs={
                'class': 'story-form__input',
                'placeholder': 'Введите имя главного героя',
            }),
            'main_character_description': forms.Textarea(attrs={
                'class': 'story-form__textarea',
                'placeholder': 'Опишите главного героя',
            }),
            'secondary_characters': forms.Textarea(attrs={
                'class': 'story-form__textarea',
                'placeholder': 'Перечислите второстепенных персонажей',
            }),
            'antagonist_name': forms.TextInput(attrs={
                'class': 'story-form__input',
                'placeholder': 'Введите имя антагониста',
            }),
            'plot_setup': forms.Select(attrs={'class': 'story-form__select'}),
            'plot_branches': forms.Select(attrs={'class': 'story-form__select'}),
            'player_choices': forms.Select(attrs={'class': 'story-form__select'}),
            'climax': forms.Select(attrs={'class': 'story-form__select'}),
            'resolution': forms.Select(attrs={'class': 'story-form__select'}),
            'visual_style': forms.Select(attrs={'class': 'story-form__select'}),
        }

    time_period = forms.ChoiceField(
        choices=StoryDraft.TIME_CHOICES,
        widget=forms.RadioSelect,
        required=True,
    )
