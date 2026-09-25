from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Category",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80, verbose_name="Название")),
                ("slug", models.SlugField(unique=True, verbose_name="Slug для фильтра")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
                ("is_active", models.BooleanField(default=True, verbose_name="Показывать")),
            ],
            options={
                "verbose_name": "Категория",
                "verbose_name_plural": "Категории",
                "ordering": ["order", "name"],
            },
        ),
        migrations.CreateModel(
            name="Feature",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("icon", models.CharField(default="↗", max_length=12, verbose_name="Иконка/символ")),
                ("title", models.CharField(max_length=100, verbose_name="Заголовок")),
                ("description", models.TextField(verbose_name="Описание")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
                ("is_active", models.BooleanField(default=True, verbose_name="Показывать")),
            ],
            options={
                "verbose_name": "Преимущество",
                "verbose_name_plural": "Преимущества",
                "ordering": ["order", "id"],
            },
        ),
        migrations.CreateModel(
            name="HeroSlide",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("badge", models.CharField(blank=True, max_length=40, verbose_name="Бейдж")),
                ("desktop_subtitle", models.CharField(max_length=80, verbose_name="Маленький текст")),
                ("desktop_title", models.CharField(max_length=80, verbose_name="Большой текст")),
                ("desktop_description", models.CharField(max_length=120, verbose_name="Описание")),
                ("phone_label", models.CharField(max_length=60, verbose_name="Текст телефона сверху")),
                ("phone_title", models.CharField(max_length=60, verbose_name="Текст телефона крупно")),
                ("phone_button", models.CharField(max_length=40, verbose_name="Текст телефона кнопка")),
                (
                    "theme",
                    models.CharField(
                        choices=[
                            ("wedding", "Свадебный"),
                            ("birthday", "День рождения"),
                            ("uzatuu", "Кыз узатуу"),
                            ("anniversary", "Юбилей"),
                            ("modern", "Современный"),
                            ("family", "Семейный"),
                        ],
                        default="wedding",
                        max_length=20,
                        verbose_name="Цветовая тема",
                    ),
                ),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
                ("is_active", models.BooleanField(default=True, verbose_name="Показывать")),
            ],
            options={
                "verbose_name": "Слайд главного экрана",
                "verbose_name_plural": "Слайды главного экрана",
                "ordering": ["order", "id"],
            },
        ),
        migrations.CreateModel(
            name="OrderStep",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("number", models.CharField(default="01", max_length=8, verbose_name="Номер")),
                ("title", models.CharField(max_length=100, verbose_name="Заголовок")),
                ("description", models.TextField(verbose_name="Описание")),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
                ("is_active", models.BooleanField(default=True, verbose_name="Показывать")),
            ],
            options={
                "verbose_name": "Шаг заказа",
                "verbose_name_plural": "Шаги заказа",
                "ordering": ["order", "id"],
            },
        ),
        migrations.CreateModel(
            name="SiteSettings",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("brand_name", models.CharField(default="Той Invite", max_length=80, verbose_name="Название сайта")),
                ("logo_text", models.CharField(default="TI", max_length=8, verbose_name="Текст в логотипе")),
                ("whatsapp_number", models.CharField(default="996700000000", max_length=30, verbose_name="Номер WhatsApp")),
                ("header_button_text", models.CharField(default="Заказать", max_length=40, verbose_name="Текст кнопки в шапке")),
                ("hero_eyebrow", models.CharField(default="Сайты-приглашения для важных событий", max_length=120, verbose_name="Верхний текст главного экрана")),
                ("hero_title", models.CharField(default="Выберите демо, а мы сделаем персональное приглашение под ваш праздник", max_length=180, verbose_name="Главный заголовок")),
                ("hero_description", models.TextField(default="Свадьба, день рождения, кыз узатуу, юбилей и другие торжества. На сайте можно показать дату, адрес, программу, фото, музыку, таймер и кнопку ответа гостей.", verbose_name="Описание главного экрана")),
                ("primary_button_text", models.CharField(default="Смотреть варианты", max_length=50, verbose_name="Первая кнопка")),
                ("secondary_button_text", models.CharField(default="Как заказать", max_length=50, verbose_name="Вторая кнопка")),
                ("stat_one_value", models.CharField(default="24 часа", max_length=50, verbose_name="Показатель 1")),
                ("stat_one_label", models.CharField(default="быстрый запуск", max_length=80, verbose_name="Подпись 1")),
                ("stat_two_value", models.CharField(default="от 3 000 сом", max_length=50, verbose_name="Показатель 2")),
                ("stat_two_label", models.CharField(default="понятная цена", max_length=80, verbose_name="Подпись 2")),
                ("stat_three_value", models.CharField(default="адаптивно", max_length=50, verbose_name="Показатель 3")),
                ("stat_three_label", models.CharField(default="телефон и компьютер", max_length=80, verbose_name="Подпись 3")),
                ("features_eyebrow", models.CharField(default="Почему это удобно", max_length=80, verbose_name="Верхний текст преимуществ")),
                ("features_title", models.CharField(default="Одна ссылка вместо долгих объяснений каждому гостю", max_length=140, verbose_name="Заголовок преимуществ")),
                ("catalog_eyebrow", models.CharField(default="Каталог демо", max_length=80, verbose_name="Верхний текст каталога")),
                ("catalog_title", models.CharField(default="Выберите стиль приглашения", max_length=120, verbose_name="Заголовок каталога")),
                ("catalog_description", models.TextField(default="Откройте понравившийся пример, сравните стиль и цену, а затем отправьте заявку на персональное приглашение.", verbose_name="Описание каталога")),
                ("steps_eyebrow", models.CharField(default="Как заказать", max_length=80, verbose_name="Верхний текст шагов")),
                ("steps_title", models.CharField(default="Клиенту нужно сделать всего четыре шага", max_length=140, verbose_name="Заголовок шагов")),
                ("order_title", models.CharField(default="Хотите такой сайт для своего события?", max_length=140, verbose_name="Заголовок заявки")),
                ("order_description", models.TextField(default="Напишите нам, и мы подберем демо под бюджет и формат праздника.", verbose_name="Описание заявки")),
                ("order_button_text", models.CharField(default="Написать в WhatsApp", max_length=60, verbose_name="Кнопка заявки")),
                ("footer_brand", models.CharField(default="Той Invite", max_length=80, verbose_name="Название в футере")),
                ("footer_description", models.CharField(default="Сайты-приглашения для свадеб, ДР, кыз узатуу и юбилеев", max_length=180, verbose_name="Описание в футере")),
            ],
            options={
                "verbose_name": "Настройки сайта",
                "verbose_name_plural": "Настройки сайта",
            },
        ),
        migrations.CreateModel(
            name="InvitationCard",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120, verbose_name="Название карточки")),
                ("description", models.TextField(verbose_name="Описание")),
                ("price", models.CharField(default="от 3 000 сом", max_length=60, verbose_name="Цена")),
                ("demo_url", models.URLField(blank=True, verbose_name="Ссылка на демо")),
                ("cover_title", models.CharField(max_length=80, verbose_name="Текст на обложке")),
                ("badge", models.CharField(blank=True, max_length=40, verbose_name="Бейдж")),
                (
                    "badge_style",
                    models.CharField(
                        choices=[("premium", "Премиум"), ("hit", "Хит"), ("sale", "Акция"), ("new", "Новинка"), ("top", "Топ")],
                        default="premium",
                        max_length=20,
                        verbose_name="Стиль бейджа",
                    ),
                ),
                (
                    "theme",
                    models.CharField(
                        choices=[
                            ("wedding", "Свадебный"),
                            ("birthday", "День рождения"),
                            ("uzatuu", "Кыз узатуу"),
                            ("anniversary", "Юбилей"),
                            ("modern", "Современный"),
                            ("family", "Семейный"),
                        ],
                        default="wedding",
                        max_length=20,
                        verbose_name="Цветовая тема",
                    ),
                ),
                ("order", models.PositiveIntegerField(default=0, verbose_name="Порядок")),
                ("is_published", models.BooleanField(default=True, verbose_name="Опубликовано")),
                ("category", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="cards", to="landing.category", verbose_name="Категория")),
            ],
            options={
                "verbose_name": "Карточка демо",
                "verbose_name_plural": "Карточки демо",
                "ordering": ["order", "id"],
            },
        ),
    ]
