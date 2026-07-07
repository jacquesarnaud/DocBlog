from django.urls import path
from .views import index,article


urlpatterns = [
    path('', index, name="index"),
    path('article-<str:numero_article>/',article, name="article"),
]