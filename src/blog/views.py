from django.shortcuts import render


def index(request):
    return render(request, "blog/index.html")


def article(request, numero_article):
    return render(request, f"blog/art_{numero_article}.html")