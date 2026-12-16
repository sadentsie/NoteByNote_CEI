from django.contrib import admin
from .models import Artist, Song, Genre, Album, Follows, Playlist, PlaylistSong, History, Profile
# Register your models here.
"""Añadimos las clases al panel de administración."""
admin.site.register(Artist)
admin.site.register(Song)
admin.site.register(Genre)
admin.site.register(Album)
admin.site.register(Follows)
admin.site.register(Playlist)
admin.site.register(PlaylistSong)
admin.site.register(History)
admin.site.register(Profile)
