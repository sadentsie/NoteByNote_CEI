from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser
from models import Song as SongCore
from django.core.exceptions import ValidationError
# Create your models here.

def validate(n):
     try:
        SongCore.validate_duration(n)
     except (TypeError, ValueError) as error:
          raise ValidationError("La duración no es válida.")

class Profile(AbstractUser):

    """Crea la clase del usuario."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

class Genre(models.Model):

    """Crea la clase para los géneros musicales."""
    id = models.UUIDField(primary_key= True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length = 150, unique = True)

    def __str__(self):
         return self.name



class Artist(models.Model):
    
    """Implementa la clase para los artistas."""
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    name = models.CharField(max_length=150)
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
    title = models.CharField(max_length=150)
    release_date = models.DateField()
    id_artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    cover = models.ImageField(upload_to="albums/")
    def __str__(self):
            return self.title

class Song(models.Model):

    """Implementa la clase para las canciones."""
    id = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)
    title = models.CharField(max_length=150)
    duration = models.PositiveIntegerField(validators = [validate])
    id_album = models.ForeignKey(Album, on_delete=models.CASCADE)
    id_genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    audio_file = models.FileField(upload_to="songs/")
    artists = models.ManyToManyField(Artist)

    def __str__(self):
                return self.title

class Playlist(models.Model):

    """Clase que implementa las listas de reproducción."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)
    id_user = models.ForeignKey(Profile, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class PlaylistSong(models.Model):
    
    """Clase que define qué canciones están en cada playlist."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id_song = models.ForeignKey(Song, on_delete=models.CASCADE)
    position = models.PositiveIntegerField()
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




     