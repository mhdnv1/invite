from django.test import TestCase
from django.urls import reverse

from .models import Category, InvitationCard, SiteSettings


class LandingTests(TestCase):
    def test_home_uses_site_settings_and_cards(self):
        settings = SiteSettings.load()
        settings.hero_title = "Главный тестовый заголовок"
        settings.save()
        category = Category.objects.create(name="Свадьба", slug="wedding")
        InvitationCard.objects.create(
            category=category,
            title="Свадьба Test",
            description="Описание",
            price="от 1 000 сом",
            demo_url="https://example.com/demo",
            preview_image_url="https://example.com/preview.jpg",
            cover_title="Cover",
            badge="Хит",
        )

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Главный тестовый заголовок")
        self.assertContains(response, "Свадьба Test")
        self.assertContains(response, "от 1 000 сом")
        self.assertContains(response, "https://example.com/preview.jpg")

    def test_zero_price_is_displayed_as_free_promo(self):
        category = Category.objects.create(name="Акция", slug="sale")
        InvitationCard.objects.create(
            category=category,
            title="Акционный сайт",
            description="Описание",
            price="0",
            cover_title="Sale",
            badge="Акция",
        )

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Бесплатно по акции")
