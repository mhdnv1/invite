import re

from django.db import models


THEME_CHOICES = [
    ("wedding", "Свадебный"),
    ("birthday", "День рождения"),
    ("uzatuu", "Кыз узатуу"),
    ("anniversary", "Юбилей"),
    ("modern", "Современный"),
    ("family", "Семейный"),
]

BADGE_STYLE_CHOICES = [
    ("premium", "Премиум"),
    ("hit", "Хит"),
    ("sale", "Акция"),
    ("new", "Новинка"),
    ("top", "Топ"),
]


class SiteSettings(models.Model):
    brand_name = models.CharField("Название сайта", max_length=80, default="Той Invite")
    logo_text = models.CharField("Текст в логотипе", max_length=8, default="TI")
    whatsapp_number = models.CharField("Номер WhatsApp", max_length=30, default="996700000000")
    header_button_text = models.CharField("Текст кнопки в шапке", max_length=40, default="Заказать")

    hero_eyebrow = models.CharField(
        "Верхний текст главного экрана",
        max_length=120,
        default="Сайты-приглашения для важных событий",
    )
    hero_title = models.CharField(
        "Главный заголовок",
        max_length=180,
        default="Выберите демо, а мы сделаем персональное приглашение под ваш праздник",
    )
    hero_description = models.TextField(
        "Описание главного экрана",
        default="Свадьба, день рождения, кыз узатуу, юбилей и другие торжества. На сайте можно показать дату, адрес, программу, фото, музыку, таймер и кнопку ответа гостей.",
    )
    primary_button_text = models.CharField("Первая кнопка", max_length=50, default="Смотреть варианты")
    secondary_button_text = models.CharField("Вторая кнопка", max_length=50, default="Как заказать")

    stat_one_value = models.CharField("Показатель 1", max_length=50, default="24 часа")
    stat_one_label = models.CharField("Подпись 1", max_length=80, default="быстрый запуск")
    stat_two_value = models.CharField("Показатель 2", max_length=50, default="от 3 000 сом")
    stat_two_label = models.CharField("Подпись 2", max_length=80, default="понятная цена")
    stat_three_value = models.CharField("Показатель 3", max_length=50, default="адаптивно")
    stat_three_label = models.CharField("Подпись 3", max_length=80, default="телефон и компьютер")

    features_eyebrow = models.CharField("Верхний текст преимуществ", max_length=80, default="Почему это удобно")
    features_title = models.CharField(
        "Заголовок преимуществ",
        max_length=140,
        default="Одна ссылка вместо долгих объяснений каждому гостю",
    )

    catalog_eyebrow = models.CharField("Верхний текст каталога", max_length=80, default="Каталог демо")
    catalog_title = models.CharField("Заголовок каталога", max_length=120, default="Выберите стиль приглашения")
    catalog_description = models.TextField(
        "Описание каталога",
        default="Откройте понравившийся пример, сравните стиль и цену, а затем отправьте заявку на персональное приглашение.",
    )

    steps_eyebrow = models.CharField("Верхний текст шагов", max_length=80, default="Как заказать")
    steps_title = models.CharField("Заголовок шагов", max_length=140, default="Клиенту нужно сделать всего четыре шага")
    order_title = models.CharField("Заголовок заявки", max_length=140, default="Хотите такой сайт для своего события?")
    order_description = models.TextField(
        "Описание заявки",
        default="Напишите нам, и мы подберем демо под бюджет и формат праздника.",
    )
    order_button_text = models.CharField("Кнопка заявки", max_length=60, default="Написать в WhatsApp")

    footer_brand = models.CharField("Название в футере", max_length=80, default="Той Invite")
    footer_description = models.CharField(
        "Описание в футере",
        max_length=180,
        default="Сайты-приглашения для свадеб, ДР, кыз узатуу и юбилеев",
    )

    class Meta:
        verbose_name = "Настройки сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return "Настройки лендинга"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        settings, _created = cls.objects.get_or_create(pk=1)
        return settings

    @property
    def whatsapp_url(self):
        number = re.sub(r"\D", "", self.whatsapp_number)
        return f"https://wa.me/{number}" if number else "#"


class Feature(models.Model):
    icon = models.CharField("Иконка/символ", max_length=12, default="↗")
    title = models.CharField("Заголовок", max_length=100)
    description = models.TextField("Описание")
    order = models.PositiveIntegerField("Порядок", default=0)
    is_active = models.BooleanField("Показывать", default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Преимущество"
        verbose_name_plural = "Преимущества"

    def __str__(self):
        return self.title


class HeroSlide(models.Model):
    badge = models.CharField("Бейдж", max_length=40, blank=True)
    desktop_subtitle = models.CharField("Маленький текст", max_length=80)
    desktop_title = models.CharField("Большой текст", max_length=80)
    desktop_description = models.CharField("Описание", max_length=120)
    phone_label = models.CharField("Текст телефона сверху", max_length=60)
    phone_title = models.CharField("Текст телефона крупно", max_length=60)
    phone_button = models.CharField("Текст телефона кнопка", max_length=40)
    theme = models.CharField("Цветовая тема", max_length=20, choices=THEME_CHOICES, default="wedding")
    order = models.PositiveIntegerField("Порядок", default=0)
    is_active = models.BooleanField("Показывать", default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Слайд главного экрана"
        verbose_name_plural = "Слайды главного экрана"

    def __str__(self):
        return self.desktop_title


class Category(models.Model):
    name = models.CharField("Название", max_length=80)
    slug = models.SlugField("Slug для фильтра", unique=True)
    order = models.PositiveIntegerField("Порядок", default=0)
    is_active = models.BooleanField("Показывать", default=True)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class InvitationCard(models.Model):
    category = models.ForeignKey(Category, verbose_name="Категория", on_delete=models.CASCADE, related_name="cards")
    title = models.CharField("Название карточки", max_length=120)
    description = models.TextField("Описание")
    price = models.CharField("Цена", max_length=60, default="от 3 000 сом")
    demo_url = models.URLField("Ссылка на демо", blank=True)
    preview_image_url = models.URLField("Ссылка на картинку превью", blank=True)
    cover_title = models.CharField("Текст на обложке", max_length=80)
    badge = models.CharField("Бейдж", max_length=40, blank=True)
    badge_style = models.CharField("Стиль бейджа", max_length=20, choices=BADGE_STYLE_CHOICES, default="premium")
    theme = models.CharField("Цветовая тема", max_length=20, choices=THEME_CHOICES, default="wedding")
    order = models.PositiveIntegerField("Порядок", default=0)
    is_published = models.BooleanField("Опубликовано", default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Карточка демо"
        verbose_name_plural = "Карточки демо"

    def __str__(self):
        return self.title

    @property
    def cover_class(self):
        return f"cover-{self.theme}"

    @property
    def safe_demo_url(self):
        return self.demo_url or "#"

    @property
    def display_price(self):
        normalized_price = self.price.strip().lower().replace(" ", "")
        free_values = {"0", "0сом", "от0сом"}
        if normalized_price in free_values:
            return "Бесплатно по акции"
        return self.price


class OrderStep(models.Model):
    number = models.CharField("Номер", max_length=8, default="01")
    title = models.CharField("Заголовок", max_length=100)
    description = models.TextField("Описание")
    order = models.PositiveIntegerField("Порядок", default=0)
    is_active = models.BooleanField("Показывать", default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Шаг заказа"
        verbose_name_plural = "Шаги заказа"

    def __str__(self):
        return f"{self.number}. {self.title}"
