from django.contrib import admin

from .models import Category, Feature, HeroSlide, InvitationCard, OrderStep, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Шапка и контакты", {"fields": ("brand_name", "logo_text", "whatsapp_number", "header_button_text")}),
        (
            "Главный экран",
            {
                "fields": (
                    "hero_eyebrow",
                    "hero_title",
                    "hero_description",
                    "primary_button_text",
                    "secondary_button_text",
                )
            },
        ),
        (
            "Показатели под главным текстом",
            {
                "fields": (
                    ("stat_one_value", "stat_one_label"),
                    ("stat_two_value", "stat_two_label"),
                    ("stat_three_value", "stat_three_label"),
                )
            },
        ),
        ("Преимущества", {"fields": ("features_eyebrow", "features_title")}),
        ("Каталог", {"fields": ("catalog_eyebrow", "catalog_title", "catalog_description")}),
        ("Как заказать", {"fields": ("steps_eyebrow", "steps_title", "order_title", "order_description", "order_button_text")}),
        ("Футер", {"fields": ("footer_brand", "footer_description")}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ("desktop_title", "badge", "theme", "order", "is_active")
    list_editable = ("order", "is_active")
    list_filter = ("theme", "is_active")
    search_fields = ("desktop_title", "desktop_subtitle", "desktop_description")


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("title", "description")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order", "is_active")
    list_editable = ("order", "is_active")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(InvitationCard)
class InvitationCardAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "price", "badge", "theme", "order", "is_published")
    list_editable = ("price", "badge", "order", "is_published")
    list_filter = ("category", "badge_style", "theme", "is_published")
    search_fields = ("title", "description", "cover_title", "price", "demo_url", "preview_image_url")


@admin.register(OrderStep)
class OrderStepAdmin(admin.ModelAdmin):
    list_display = ("number", "title", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("title", "description")
