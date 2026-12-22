from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser
from models import Song as SongCore, Album as AlbumCore, Artist as ArtistCore, Playlist as PlaylistCore, Genre as GenreCore, PlaylistSong as PlaylistSongCore
from django.core.exceptions import ValidationError
# Create your models here.


def validate_duration(n):
     try:
        SongCore.validate_duration(n)
     except (TypeError, ValueError) as error:
          raise ValidationError("La duración no es válida.")
validate = validate_duration

def validate_title_song(n):
    try:
         SongCore.validate_title(n)
    except (TypeError, ValueError) as error:
         raise ValidationError("El título de la canción no es válido.")

def validate_title_album(n):
    try:
         AlbumCore.validate_title(n)
    except (TypeError, ValueError) as error:
         raise ValidationError("El título del álbum no es válido.")

def validate_name_artist(n):
    try:
        ArtistCore.validate_name(n)
    except (TypeError, ValueError) as error:
        raise ValidationError("El nombre del artista no es válido.")

def validate_name_playlist(n):
    try:
         PlaylistCore.validate_name(n)
    except(TypeError, ValueError) as error:
         raise ValidationError("El nombre de la playlist no es válido.")

def validate_name_genre(n):
    try:
          GenreCore.validate_name(n)
    except(TypeError, ValueError) as error:
        raise ValidationError("El nombre del género no es válido.")

def validate_position(n):
    try:
         PlaylistSongCore.validate_position(n)
    except(TypeError, ValueError) as error:
         raise ValidationError("La posición no es válida.")

class Profile(AbstractUser):

    """Crea la clase del usuario."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

class Genre(models.Model):

    """Crea la clase para los géneros musicales."""
    id = models.UUIDField(primary_key= True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length = 150, unique = True, validators=[validate_name_genre])

    def __str__(self):
         return self.name



class Artist(models.Model):
    
    """Implementa la clase para los artistas."""
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    name = models.CharField(max_length=150, validators = [validate_name_artist])
    bio = models.TextField()
    image = models.ImageField(upload_to="artists/")
    def __str__(self):
        return self.name

class Follows(models.Model):

    """Implementa la clase para representar el seguimiento entre usuarios y artistas."""
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    id_user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    id_artist = models.ForeignKey("Artist", on_delete=models.CASCADE)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["id_user", "id_artist"],
                name="unique_follow"
            )
        ]

class Album(models.Model):

    """Implementa la clase para los álbumes."""
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    title = models.CharField(max_length=150, validators = [validate_title_album])
    release_date = models.DateField()
    id_artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    cover = models.ImageField(upload_to="albums/")
    def __str__(self):
            return self.title

class Song(models.Model):

    """Implementa la clase para las canciones."""
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    title = models.CharField(max_length=150, validators = [validate_title_song])
    duration = models.PositiveIntegerField(validators = [validate_duration])
    id_album = models.ForeignKey(Album, on_delete=models.CASCADE)
    id_genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    audio_file = models.FileField(upload_to="songs/")
    artists = models.ManyToManyField(Artist)

    def __str__(self):
                return self.title

class Playlist(models.Model):

    """Clase que implementa las listas de reproducción."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=150, validators = [validate_name_playlist])
    created_at = models.DateTimeField(auto_now_add=True)
    id_user = models.ForeignKey(Profile, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class PlaylistSong(models.Model):
    
    """Clase que define qué canciones están en cada playlist."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id_song = models.ForeignKey(Song, on_delete=models.CASCADE)
    position = models.PositiveIntegerField(validators=[validate_position])
    id_playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["id_song", "id_playlist"],
                name="unique_playlist"
            ),
            models.UniqueConstraint(
                fields=["id_playlist", "position"],
                name="unique_position"
            )
        ]


class History(models.Model):

    """Clase que representa el historial de escucha de un usuario."""
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    id_user = models.ForeignKey(Profile, on_delete=models.CASCADE)
    id_song = models.ForeignKey(Song, on_delete=models.CASCADE)
    played_at = models.DateTimeField(auto_now_add=True)




     