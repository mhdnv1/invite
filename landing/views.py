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
    }
    return render(request, "landing/home.html", context)
