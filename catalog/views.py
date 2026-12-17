from django.shortcuts import render, redirect
from .models import Song
from .forms import RegisterForm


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


