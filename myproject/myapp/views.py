from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.urls import reverse
import requests

from .forms import StoryDraftForm


TIME_TO_API = {
    "ancient": "древность",
    "medieval": "средневековье",
    "modern": "современность",
}

GENRE_TO_API = {
    "horror": "хоррор",
    "fantasy": "фентези",
    "sci_fi": "фантастика",
    "slice_of_life": "повседневность",
    "romance": "романтика",
}

TONE_TO_API = {
    "funny": "веселый",
    "sad": "грустный",
}

VISUAL_STYLE_TO_API = {
    "anime": "аниме",
    "realism": "реализм",
    "drawn": "рисованная графика",
}

VISUAL_STYLE_TO_EN = {
    "anime": "anime",
    "realism": "realism",
    "drawn": "drawn",
}

PLOT_SETUP_TO_API = {
    "chance_meeting": "случайная встреча",
    "moving_city": "переезд в новый город",
    "mysterious_letter": "таинственное письмо",
    "strange_incident": "необычное происшествие",
    "important_mission": "важное поручение",
    "journey_beginning": "начало путешествия",
    "memory_loss": "потеря памяти",
    "missing_person": "пропажа человека",
    "unexpected_inheritance": "неожиданное наследство",
    "family_conflict": "семейный конфликт",
}

PLOT_BRANCHES_TO_API = {
    "romantic_line": "романтическая линия",
    "detective_branch": "детективная ветка",
    "mystic_line": "мистическая линия",
    "political_intrigue": "политическая интрига",
    "friendship_line": "линия дружбы",
    "past_secret": "тайна прошлого",
    "faction_conflict": "конфликт фракций",
    "hero_path": "путь героя",
}

PLAYER_CHOICES_TO_API = {
    "choose_ally": "выбор союзника/романтического интереса",
    "trust_or_not": "доверять или нет",
    "save_or_sacrifice": "спасти или пожертвовать",
    "confess_or_hide": "признаться в чувствах или скрыть",
    "choose_side": "выбрать сторону конфликта",
    "follow_rules_or_break": "следовать правилам или нарушить",
    "mercy_or_hardness": "милосердие или жесткость",
    "risk_or_avoid": "рискнуть или избегать опасности",
    "tell_truth_or_lie": "сказать правду или соврать",
    "use_ability_or_refuse": "применить способность или отказаться",
}

CLIMAX_TO_API = {
    "main_secret_revealed": "раскрытие главной тайны",
    "betrayal": "предательство",
    "antagonist_clash": "столкновение с антагонистом",
    "shocking_truth": "шокирующее открытие о себе",
    "plot_twist": "поворот сюжета",
    "world_fate_choice": "выбор судьбы мира/группы",
    "timed_situation": "ситуация на время",
    "allies_conflict": "конфликт союзников",
    "hero_sacrifice": "жертва героя или другого персонажа",
}

RESOLUTION_TO_API = {
    "victory_over_antagonist": "победа над антагонистом",
    "reconciliation": "примирение сторон",
    "escape_or_rescue": "спасение/побег",
    "mission_success": "успешное выполнение миссии",
    "tragic_loss": "трагическая потеря",
    "relationship_break": "разрыв отношений",
    "group_unity": "объединение группы",
    "return_to_normal": "возвращение к нормальной жизни",
    "new_path": "начало нового пути",
    "open_ending": "открытый финал",
}


def index(request):
    return render(request, "myapp/index.html")


def home(request):
    return render(request, "myapp/index.html")


def _parse_character_names(raw_text: str) -> list[str]:
    if not raw_text:
        return []

    normalized = raw_text.replace("\n", ",").replace(";", ",")
    result = []

    for part in normalized.split(","):
        name = part.strip()
        if name and name not in result:
            result.append(name)

    return result


def _build_user_prompt(draft) -> str:
    parts = [
        "Создай визуальную новеллу на основе следующих параметров.",
        f"Эпоха: {draft.get_time_period_display()}.",
        f"Жанр: {draft.get_genre_display()}.",
        f"Тон: {draft.get_tone_display()}.",
        f"Главный герой: {draft.main_character_name}.",
    ]

    if draft.main_character_description:
        parts.append(f"Описание главного героя: {draft.main_character_description}.")


    extra_names = _parse_character_names(draft.secondary_characters)
    if draft.antagonist_name:
        antagonist = draft.antagonist_name.strip()
        if antagonist:
            extra_names.append(antagonist)

    extra_names = list(dict.fromkeys(extra_names))

    if extra_names:
        parts.append("Другие важные персонажи: " + ", ".join(extra_names) + ".")

    parts.extend([
        f"Завязка: {draft.get_plot_setup_display()}.",
        f"Основная ветка: {draft.get_plot_branches_display()}.",
        f"Ключевой выбор: {draft.get_player_choices_display()}.",
        f"Кульминация: {draft.get_climax_display()}.",
        f"Развязка: {draft.get_resolution_display()}.",
    ])

    if draft.visual_style:
        parts.append(f"Графический стиль: {draft.get_visual_style_display()}.")

    return "\n".join(parts)


def _build_plot_prefs(draft) -> dict:
    return {
        "hook": [PLOT_SETUP_TO_API[draft.plot_setup]],
        "main_branches": [PLOT_BRANCHES_TO_API[draft.plot_branches]],
        "key_player_choices": [PLAYER_CHOICES_TO_API[draft.player_choices]],
        "climax": [CLIMAX_TO_API[draft.climax]],
        "resolution": [RESOLUTION_TO_API[draft.resolution]],
    }


def _draft_to_fastapi_payload(draft) -> dict:
    extra_names = _parse_character_names(draft.secondary_characters)

    if draft.antagonist_name:
        antagonist = draft.antagonist_name.strip()
        if antagonist and antagonist not in extra_names:
            extra_names.append(antagonist)

    payload = {
        "user_prompt": _build_user_prompt(draft),
        "time_choice": TIME_TO_API.get(draft.time_period),
        "genre_choice": GENRE_TO_API.get(draft.genre),
        "tone_choice": TONE_TO_API.get(draft.tone),
        "mc_name": draft.main_character_name,
        "mc_description": draft.main_character_description or None,
        "extra_character_names": extra_names or None,
        "plot_prefs": _build_plot_prefs(draft),
        "plot_freeform": None,
        "graphic_style": VISUAL_STYLE_TO_API.get(draft.visual_style) if draft.visual_style else None,
        "story_length": "medium",
        "max_branches": 3,
        "tone": "balanced",
        "artstyle": VISUAL_STYLE_TO_EN.get(draft.visual_style, "anime"),
        "generate_images": True,
    }
    return payload


def _fastapi_post(path: str, payload: dict) -> tuple[int, dict]:
    url = f"{settings.FASTAPI_BASE_URL}{path}"
    response = requests.post(url, json=payload, timeout=settings.FASTAPI_TIMEOUT)

    try:
        data = response.json()
    except ValueError:
        data = {"detail": response.text}

    return response.status_code, data


def _fastapi_get(path: str) -> tuple[int, dict]:
    url = f"{settings.FASTAPI_BASE_URL}{path}"
    response = requests.get(url, timeout=settings.FASTAPI_TIMEOUT)

    try:
        data = response.json()
    except ValueError:
        data = {"detail": response.text}

    return response.status_code, data


def story_create(request):
    if request.method == "POST":
        form = StoryDraftForm(request.POST)
        if form.is_valid():
            draft = form.save()

            try:
                payload = _draft_to_fastapi_payload(draft)
                status_code, api_data = _fastapi_post("/generate/start", payload)

                if status_code >= 400:
                    detail = api_data.get("detail") or api_data.get("message") or "Неизвестная ошибка FastAPI"
                    form.add_error(None, f"FastAPI вернул ошибку: {detail}")
                    return render(request, "myapp/story_create.html", {"form": form})

                generation_id = api_data["generation_id"]

                request.session["generation_id"] = generation_id
                request.session["draft_id"] = draft.id

                return redirect(f"{reverse('generation_progress')}?gid={generation_id}")

            except requests.RequestException as e:
                form.add_error(None, f"Не удалось подключиться к FastAPI: {e}")

        return render(request, "myapp/story_create.html", {"form": form})


    form = StoryDraftForm()
    return render(request, "myapp/story_create.html", {"form": form})


def generation_progress(request):
    generation_id = request.GET.get("gid") or request.session.get("generation_id")
    if not generation_id:
        return redirect("story_create")

    agents = [
        {"key": "setting", "label": "АГЕНТ СЕТИНГА"},
        {"key": "orchestrator", "label": "ОРКЕСТРАТОР"},
        {"key": "outline", "label": "АГЕНТ ПРЕДЫСТОРИИ"},
        {"key": "char", "label": "АГЕНТ ПЕРСОНАЖЕЙ"},
        {"key": "loc", "label": "АГЕНТ ЛОКАЦИЙ"},
        {"key": "branch", "label": "АГЕНТ ГРАФОВ"},
        {"key": "writer", "label": "АГЕНТ ПИСАТЕЛЬ"},
        {"key": "critic", "label": "АГЕНТ КРИТИК"},
        {"key": "visual", "label": "АГЕНТ ВИЗУАЛИЗАЦИИ"},
    ]

    return render(
        request,
        "myapp/generation_progress.html",
        {
            "agents": agents,
            "generation_id": generation_id,
        },
    )


def generation_progress_state(request):
    generation_id = request.GET.get("gid") or request.session.get("generation_id")
    if not generation_id:
        return JsonResponse({"detail": "generation_id is required"}, status=400)

    try:
        status_code, data = _fastapi_get(f"/generate/progress/{generation_id}")
        return JsonResponse(data, status=status_code)
    except requests.RequestException as e:
        return JsonResponse({"detail": f"FastAPI недоступен: {e}"}, status=502)


def generation_result_state(request):
    generation_id = request.GET.get("gid") or request.session.get("generation_id")
    if not generation_id:
        return JsonResponse({"detail": "generation_id is required"}, status=400)

    try:
        status_code, data = _fastapi_get(f"/generate/result/{generation_id}")
        return JsonResponse(data, status=status_code)
    except requests.RequestException as e:
        return JsonResponse({"detail": f"FastAPI недоступен: {e}"}, status=502)
