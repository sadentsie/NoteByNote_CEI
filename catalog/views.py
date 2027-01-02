from django.shortcuts import render, redirect, get_object_or_404
from .models import Song, Playlist, PlaylistSong
from .forms import RegisterForm, PlaylistForm, PlaylistSongForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST 
from exceptions import RepeteatedSongError
from django.db.models import Max
from django.contrib import messages
import logging

logger = logging.getLogger("catalog")


@login_required
def catalog(request):
    """Función que muestra todas las canciones."""
    songs = Song.objects.all()
    playlists = PlaylistSongForm()
    playlists.fields["id_playlist"].queryset = Playlist.objects.filter(id_user = request.user)
    search = request.GET.get("search", "")
    if search != "":
        songs = (Song.objects.filter(title__icontains = search) | Song.objects.filter(id_album__title__icontains = search) | Song.objects.filter(artists__name__icontains = search)).distinct()
        
    return render(request, "catalog.html", context = {"songs": songs, "playlists": playlists})

def register(request):
    reg = RegisterForm()
    if request.method == 'POST':
        reg = RegisterForm(request.POST)
        if reg.is_valid():
            reg.save()
            logger.info("El usuario se ha registrado correctamente.")
            return redirect("/")
    return render(request, "register.html", context = {"registro": reg})


def login_user(request):
    log = AuthenticationForm(request)
    if request.method == 'POST':
        log = AuthenticationForm(request, request.POST)
        if log.is_valid():
            user = log.get_user()
            login(request, user)
            logger.info("Se ha iniciado sesión.")
            return redirect("/")
        logger.warning("Las credenciales no eran correctas.")
    return render(request, "login.html", context = {"data": log})
    

@require_POST
def logout_user(request):
    logout(request)
    logger.info("Sesión cerrada correctamente.")
    return redirect("/login_user/")

@login_required
def create_playlist(request):
    form = PlaylistForm()
    if request.method == 'POST':
        data = request.POST
        form = PlaylistForm(data)
        if form.is_valid():
            playlist = form.save(commit= False)
            playlist.id_user = request.user
            playlist.save()
            logger.info("Playlist creada correctamente.")
            return redirect("/")
    return render(request, "create_playlist.html", context = {"form": form})

@login_required
def show_playlist(request):
    data = Playlist.objects.filter(id_user = request.user)
    return render(request, "my_playlists.html", context = {"data": data})

@login_required
def add_song_to_playlist(request, song_id):
    song = get_object_or_404(Song, id = song_id)
    form = PlaylistSongForm()
    form.fields["id_playlist"].queryset = Playlist.objects.filter(id_user = request.user)
    if request.method == 'POST':
        form = PlaylistSongForm(request.POST)
        form.fields["id_playlist"].queryset = Playlist.objects.filter(id_user = request.user)
        if form.is_valid():
            playlist_song = form.save(commit = False)
            playlist_song.id_song = song
            try:
                if PlaylistSong.objects.filter(id_song = song, id_playlist = playlist_song.id_playlist).exists():
                    logger.warning("La canción está repetida, no se puede añadir.")
                    raise RepeteatedSongError("La canción ya está en la playlist.")
            except RepeteatedSongError as error:
                messages.error(request, str(error))
                return redirect("/")
            else:
                position_max = PlaylistSong.objects.filter(id_playlist = playlist_song.id_playlist).aggregate(Max("position"))
                if position_max["position__max"] is None:
                    playlist_song.position = 1
                else:
                    playlist_song.position = position_max["position__max"] + 1
                playlist_song.save()
                logger.info("Canción añadida correctamente.")
                messages.success(request, str("La canción se ha añadido correctamente."))
                return redirect("/")
    return redirect("/")

@login_required
def playlist_detail(request, playlist_id):
    playlist = get_object_or_404(Playlist, id = playlist_id, id_user = request.user)
    content = PlaylistSong.objects.filter(id_playlist = playlist_id).order_by("position")
    return render(request, "playlist_detail.html", context = {"playlist": playlist, "content": content})

@login_required 
@require_POST
def remove_song_from_playlist(request, playlist_song_id):
    object = get_object_or_404(PlaylistSong, id = playlist_song_id, id_playlist__id_user = request.user)
    object_id = object.id_playlist.id
    object.delete()
    logger.info("Canción eliminada correctamente.")
    return redirect(f"/playlist_detail/{object_id}/")

@login_required
@require_POST
def delete_playlist(request, playlist_id):
    playlist = get_object_or_404(Playlist, id = playlist_id, id_user = request.user)
    playlist.delete()
    logger.info("Playlist eliminada correctamente.")
    return redirect("/my_playlists/")



       








