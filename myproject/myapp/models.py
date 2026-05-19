from django.db import models


class StoryDraft(models.Model):
    TIME_CHOICES = [
        ('ancient', 'Древность'),
        ('medieval', 'Средневековье'),
        ('modern', 'Современность'),
    ]

    GENRE_CHOICES = [
        ('horror', 'Хоррор'),
        ('fantasy', 'Фэнтези'),
        ('sci_fi', 'Фантастика'),
        ('slice_of_life', 'Повседневность'),
        ('romance', 'Романтика'),
    ]

    TONE_CHOICES = [
        ('funny', 'Веселый'),
        ('sad', 'Грустный'),
    ]

    PLOT_SETUP_CHOICES = [
        ('chance_meeting', 'Случайная встреча'),
        ('moving_city', 'Переезд в новый город'),
        ('mysterious_letter', 'Таинственное письмо'),
        ('strange_incident', 'Необычное происшествие'),
        ('important_mission', 'Важное поручение'),
        ('journey_beginning', 'Начало путешествия'),
        ('memory_loss', 'Потеря памяти'),
        ('missing_person', 'Пропажа человека'),
        ('unexpected_inheritance', 'Неожиданное наследство'),
        ('family_conflict', 'Семейный конфликт'),
    ]

    PLOT_BRANCHES_CHOICES = [
        ('romantic_line', 'Романтическая линия'),
        ('detective_branch', 'Детективная ветка'),
        ('mystic_line', 'Мистическая линия'),
        ('political_intrigue', 'Политическая интрига'),
        ('friendship_line', 'Линия дружбы'),
        ('past_secret', 'Тайна прошлого'),
        ('faction_conflict', 'Конфликт фракций'),
        ('hero_path', 'Путь героя'),
    ]

    PLAYER_CHOICES_OPTIONS = [
        ('choose_ally', 'Выбор союзника / романтического интереса'),
        ('trust_or_not', 'Доверять или нет'),
        ('save_or_sacrifice', 'Спасти или пожертвовать'),
        ('confess_or_hide', 'Признаться в чувствах или скрыть'),
        ('choose_side', 'Выбрать сторону конфликта'),
        ('follow_rules_or_break', 'Следовать правилам или нарушить'),
        ('mercy_or_hardness', 'Милосердие или жесткость'),
        ('risk_or_avoid', 'Рискнуть или избегать опасности'),
        ('tell_truth_or_lie', 'Сказать правду или соврать'),
        ('use_ability_or_refuse', 'Применить способность или отказаться'),
    ]

    CLIMAX_CHOICES = [
        ('main_secret_revealed', 'Раскрытие главной тайны'),
        ('betrayal', 'Предательство'),
        ('antagonist_clash', 'Столкновение с антагонистом'),
        ('shocking_truth', 'Шокирующее открытие о себе'),
        ('plot_twist', 'Поворот сюжета'),
        ('world_fate_choice', 'Выбор судьбы мира / группы'),
        ('timed_situation', 'Ситуация на время'),
        ('allies_conflict', 'Конфликт союзников'),
        ('hero_sacrifice', 'Жертва героя или другого персонажа'),
    ]

    RESOLUTION_CHOICES = [
        ('victory_over_antagonist', 'Победа над антагонистом'),
        ('reconciliation', 'Примирение сторон'),
        ('escape_or_rescue', 'Спасение / побег'),
        ('mission_success', 'Успешное выполнение миссии'),
        ('tragic_loss', 'Трагическая потеря'),
        ('relationship_break', 'Разрыв отношений'),
        ('group_unity', 'Объединение группы'),
        ('return_to_normal', 'Возвращение к нормальной жизни'),
        ('new_path', 'Начало нового пути'),
        ('open_ending', 'Открытый финал'),
    ]

    VISUAL_STYLE_CHOICES = [
        ('anime', 'Аниме'),
        ('realism', 'Реализм'),
        ('drawn', 'Рисованная графика'),
    ]


    time_period = models.CharField(
        max_length=20,
        choices=TIME_CHOICES,
        verbose_name='Время',
    )
    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES,
        verbose_name='Жанр',
    )
    tone = models.CharField(
        max_length=10,
        choices=TONE_CHOICES,
        verbose_name='Тон',
    )
    main_character_name = models.CharField(
        max_length=255,
        verbose_name='Имя главного героя',
    )
    main_character_description = models.TextField(
        blank=True,
        verbose_name='Описание главного героя',
    )
    secondary_characters = models.TextField(
        blank=True,
        verbose_name='Список имен второстепенных персонажей',
        help_text='Можно перечислить через запятую',
    )
    antagonist_name = models.CharField(
        max_length=255,
        blank=True,
        verbose_name='Имя антагониста',
    )
    plot_setup = models.CharField(
        max_length=40,
        choices=PLOT_SETUP_CHOICES,
        verbose_name='Завязка',
    )
    plot_branches = models.CharField(
        max_length=40,
        choices=PLOT_BRANCHES_CHOICES,
        verbose_name='Основные сюжетные ветки',
    )
    player_choices = models.CharField(
        max_length=40,
        choices=PLAYER_CHOICES_OPTIONS,
        verbose_name='Ключевые выборы игрока',
    )
    climax = models.CharField(
        max_length=40,
        choices=CLIMAX_CHOICES,
        verbose_name='Кульминация',
    )
    resolution = models.CharField(
        max_length=40,
        choices=RESOLUTION_CHOICES,
        verbose_name='Развязка',
    )
    visual_style = models.CharField(
        max_length=20,
        choices=VISUAL_STYLE_CHOICES,
        blank=True,
        verbose_name='Графический стиль',
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Черновик истории'
        verbose_name_plural = 'Черновики историй'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.get_genre_display()} / {self.main_character_name}'
