from django.contrib.auth.forms import UserCreationForm
from .models import Profile, Playlist, PlaylistSong
from django.forms import ModelForm

class RegisterForm(UserCreationForm):
    class Meta:
        model = Profile
        fields = ["username", "first_name", "last_name", "email"] 

class PlaylistForm(ModelForm):
    class Meta:
        model = Playlist
        fields = ["name"]
        labels = {"name": "Nombre de la Playlist"}

class PlaylistSongForm(ModelForm):
    class Meta:
        model = PlaylistSong
        fields = ["id_playlist"]
        labels = {"id_playlist": "Selecciona una Playlist"}
       
