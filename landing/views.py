from django.conf import settings as django_settings
from django.http import HttpResponse
from django.shortcuts import render

from .models import Category, Feature, HeroSlide, InvitationCard, OrderStep, SiteSettings


def home(request):
    settings = SiteSettings.load()
    categories = Category.objects.filter(is_active=True)
    cards = InvitationCard.objects.filter(is_published=True, category__is_active=True).select_related("category")
    context = {
        "settings": settings,
        "slides": HeroSlide.objects.filter(is_active=True),
        "features": Feature.objects.filter(is_active=True),
        "categories": categories,
        "cards": cards,
        "steps": OrderStep.objects.filter(is_active=True),
        "adsense_client": django_settings.GOOGLE_ADSENSE_CLIENT,
        "adsense_slot": django_settings.GOOGLE_ADSENSE_SLOT,
    }
    return render(request, "landing/home.html", context)


def ads_txt(request):
    client = django_settings.GOOGLE_ADSENSE_CLIENT.strip()
    publisher_id = client.removeprefix("ca-")

    if not publisher_id:
        return HttpResponse("", content_type="text/plain")

    return HttpResponse(
        f"google.com, {publisher_id}, DIRECT, f08c47fec0942fa0\n",
        content_type="text/plain",
    )
