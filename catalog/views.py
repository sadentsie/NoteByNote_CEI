from django.shortcuts import render, redirect
from .models import Song
from .forms import RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST 


@login_required
def catalog(request):
    """Función que muestra todas las canciones."""
    songs = Song.objects.all()
    search = request.GET.get("search", "")
    if search != "":
        songs = (Song.objects.filter(title__icontains = search) | Song.objects.filter(id_album__title__icontains = search) | Song.objects.filter(artists__name__icontains = search)).distinct()
        
    return render(request, "catalog.html", context = {"songs": songs})

def register(request):
    reg = RegisterForm()
    if request.method == 'POST':
        reg = RegisterForm(request.POST)
        if reg.is_valid():
            reg.save()
            return redirect("/")
    return render(request, "register.html", context = {"registro": reg})


def login_user(request):
    log = AuthenticationForm(request)
    if request.method == 'POST':
        log = AuthenticationForm(request, request.POST)
        if log.is_valid():
            user = log.get_user()
            login(request, user)
            return redirect("/")
    return render(request, "login.html", context = {"data": log})

@require_POST
def logout_user(request):
    logout(request)
    return redirect("/login_user/")


