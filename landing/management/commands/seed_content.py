from django.core.management.base import BaseCommand

from landing.models import Category, Feature, HeroSlide, InvitationCard, OrderStep, SiteSettings


class Command(BaseCommand):
    help = "Create initial content for the invitation landing page."

    def handle(self, *args, **options):
        SiteSettings.load()

        slides = [
            {
                "badge": "Премиум",
                "desktop_subtitle": "Aidar & Aizhan",
                "desktop_title": "12.10.2026",
                "desktop_description": "Ресторан • Bishkek",
                "phone_label": "Wedding Day",
                "phone_title": "A + A",
                "phone_button": "RSVP",
                "theme": "wedding",
            },
            {
                "badge": "Хит",
                "desktop_subtitle": "Happy Birthday",
                "desktop_title": "Амина 25",
                "desktop_description": "Вечеринка • 19:00",
                "phone_label": "Party",
                "phone_title": "25",
                "phone_button": "Join",
                "theme": "birthday",
            },
            {
                "badge": "Акция",
                "desktop_subtitle": "Кыз узатуу",
                "desktop_title": "Айсулуу",
                "desktop_description": "Проводы невесты • 18:30",
                "phone_label": "Invite",
                "phone_title": "Кыз узатуу",
                "phone_button": "Карта",
                "theme": "uzatuu",
            },
        ]
        for order, data in enumerate(slides, start=1):
            HeroSlide.objects.update_or_create(desktop_title=data["desktop_title"], defaults={**data, "order": order})

        features = [
            {
                "icon": "₸",
                "title": "Цена зависит от красоты",
                "description": "У каждого демо будет своя стоимость: простое, с анимациями, премиум или индивидуальное.",
            },
            {
                "icon": "↗",
                "title": "Готовая ссылка",
                "description": "Клиент получает сайт, который удобно отправить в WhatsApp, Telegram или Instagram.",
            },
        ]
        for order, data in enumerate(features, start=1):
            Feature.objects.update_or_create(title=data["title"], defaults={**data, "order": order})

        category_data = [
            ("Свадьба", "wedding"),
            ("День рождения", "birthday"),
            ("Кыз узатуу", "uzatuu"),
            ("Юбилей", "anniversary"),
        ]
        categories = {}
        for order, (name, slug) in enumerate(category_data, start=1):
            category, _created = Category.objects.update_or_create(slug=slug, defaults={"name": name, "order": order})
            categories[slug] = category

        cards = [
            ("wedding", "Свадьба “Elegant”", "Музыка, таймер, карта, RSVP и фотогалерея.", "от 8 000 сом", "Elegant Wedding", "Премиум", "premium", "wedding"),
            ("birthday", "День рождения “Party”", "Яркий дизайн, программа вечера и кнопка подтверждения.", "от 4 000 сом", "Birthday Party", "Хит", "hit", "birthday"),
            ("uzatuu", "Кыз узатуу “Аруу”", "Нежное приглашение с программой, адресом и фото семьи.", "от 5 000 сом", "Кыз узатуу", "Акция", "sale", "uzatuu"),
            ("anniversary", "Юбилей “Classic”", "Строгий стиль, расписание, карта и список важных деталей.", "от 4 500 сом", "Jubilee Night", "Новинка", "new", "anniversary"),
            ("wedding", "Свадьба “Modern”", "Минималистичный экран, плавные анимации и акцент на фото.", "от 6 000 сом", "Modern Love", "Топ", "top", "modern"),
            ("uzatuu", "Кыз узатуу “Салт”", "Теплый семейный стиль, музыка, таймер и отдельный блок пожеланий.", "от 7 000 сом", "Family Ceremony", "Премиум", "premium", "family"),
        ]
        for order, (category_slug, title, description, price, cover_title, badge, badge_style, theme) in enumerate(cards, start=1):
            InvitationCard.objects.update_or_create(
                title=title,
                defaults={
                    "category": categories[category_slug],
                    "description": description,
                    "price": price,
                    "cover_title": cover_title,
                    "badge": badge,
                    "badge_style": badge_style,
                    "theme": theme,
                    "order": order,
                    "is_published": True,
                },
            )

        steps = [
            ("01", "Выбрать демо", "Клиент открывает каталог и выбирает подходящий стиль."),
            ("02", "Отправить данные", "Имена, дату, адрес, фото, музыку и текст приглашения."),
            ("03", "Получить превью", "Мы собираем сайт и отправляем ссылку на проверку."),
            ("04", "Опубликовать", "После правок клиент получает готовую ссылку для гостей."),
        ]
        for order, (number, title, description) in enumerate(steps, start=1):
            OrderStep.objects.update_or_create(title=title, defaults={"number": number, "description": description, "order": order})

        self.stdout.write(self.style.SUCCESS("Initial landing content is ready."))
