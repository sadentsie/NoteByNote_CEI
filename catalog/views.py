from django.shortcuts import render
from .models import Song

def catalog(request):
    """Función que muestra todas las canciones."""
    songs = Song.objects.all()
    return render(request, "catalog.html", context = {"songs": songs})