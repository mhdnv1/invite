from django.contrib import admin
from django.urls import path

from landing.views import ads_txt, home


urlpatterns = [
    path("", home, name="home"),
    path("ads.txt", ads_txt, name="ads_txt"),
    path("admin/", admin.site.urls),
]
