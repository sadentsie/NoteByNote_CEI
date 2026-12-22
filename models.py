from exceptions import NonExistentSongError, EmptyListError, RepeatedUserError, NonExistentUserError
import re

class Song:

    """Clase que representa una canción."""

    def __init__(self, id, title, duration, album, id_genre, audio_file, artists):
        """Constructor de la clase Song."""
        self.__id = id
        self.title = title
        self.validate_duration(duration)
        self.__duration = duration
        if isinstance(album, Album) == False:
            raise TypeError("El Album no es clase Album")
        self.__album = album
        self.__audio_file = audio_file
        if isinstance(artists, list) == False:
            raise TypeError("La lista debe ser de objetos Artista.")
        if len(artists) == 0:
            raise EmptyListError("La lista de Artistas de la canción no puede estar vacía.")
        for artist in artists:
            if isinstance(artist, Artist) == False:
                raise TypeError("Todos los objetos dentro de la lista deben ser Artists.")
        self.__artists = artists
        self.__id_genre = id_genre

    """Métodos getters."""
    @property
    def id(self):
        return self.__id

    @property
    def title(self):
        return self.__title

    @property
    def duration(self):
        return self.__duration

    @property
    def audio_file(self):
        return self.__audio_file

    @property
    def artists(self):
        return self.__artists

    @property
    def album(self):
        return self.__album

    @property
    def genre(self):
        return self.__id_genre
    
    """Métodos setters."""
    @title.setter
    def title(self, new_title):
        self.validate_title(new_title)
        self.__title = new_title

    """Métodos validadores."""
    @staticmethod
    def validate_duration(duration):
        if isinstance(duration, int) == False:
            raise TypeError("La duración debe ser un entero.")
        if duration <= 0:
            raise ValueError("La duración debe ser mayor a 0")

    @staticmethod
    def validate_title(title):
        if isinstance(title, str) == False:
            raise TypeError("El título debe ser texto.")
        if title.strip() == "":
            raise ValueError("El título no puede estar vacío.")


class Artist:

    """Clase que representa un artista dentro de la plataforma."""

    def __init__(self, id, name, bio, image):
        """Constructor de la clase Artist."""
        self.__id = id
        self.name = name
        self.bio = bio
        self.image = image

    """Métodos getters."""
    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def bio(self):
        return self.__bio

    @property
    def image(self):
        return self.__image


    """Métodos setters."""
    @name.setter
    def name(self, new_name):
        self.validate_name(new_name)
        self.__name = new_name

    @bio.setter
    def bio(self, new_bio):
        self.__bio = new_bio

    @image.setter
    def image(self, new_image):
        self.__image = new_image

    """Métodos validadores."""
    @staticmethod
    def validate_name(name):
        if isinstance(name, str) == False:
            raise TypeError("El nombre del artista debe ser texto.")
        if name.strip() == "":
            raise ValueError("El nombre del artista no puede estar vacío.")


class Album:

    """Clase que representa los álbumes de cada artista"""

    def __init__(self, id, title, release_date, id_artist, cover):
        """Constructor de la clase Album."""
        self.__id = id
        self.title = title
        self.__release_date = release_date
        self.__id_artist = id_artist
        self.cover = cover


    """Métodos getters."""
    @property
    def id(self):
        return self.__id

    @property 
    def title(self):
        return self.__title

    @property
    def release_date(self):
        return self.__release_date

    @property 
    def artist(self):
        return self.__id_artist

    @property
    def cover(self):
        return self.__cover
    
    """Métodos setters."""
    @title.setter
    def title(self, new_title):
        self.validate_title(new_title)
        self.__title = new_title

    @cover.setter
    def cover(self, new_cover):
        self.__cover = new_cover

    """Métodos validadores."""
    @staticmethod
    def validate_title(title):
        if isinstance(title, str) == False:
            raise TypeError("El título debe ser texto.")
        if title.strip() == "":
            raise ValueError("El título no puede estar vacío.")


class Genre:

    """Clase que representa los géneros musicales."""

    def __init__(self, id, name):
        """Constructor de la clase Genre."""
        self.__id = id
        self.validate_name(name)
        self.__name = name

    """Métodos getters."""
    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    """Métodos validadores."""
    @staticmethod
    def validate_name(name):
            if isinstance(name, str) == False:
                raise TypeError("El nombre del género debe ser texto.")
            if name.strip() == "":
                raise ValueError("El nombre del género no puede estar vacío.")


class Profile:

    """Clase que representa a un usuario de la plataforma."""

    def __init__(self, id, username, name, surname, email, password, created_at):
        """Constructor de la clase Profile."""
        self.__id = id
        self.username = username
        if name.strip() == "":
            raise ValueError("El nombre no puede quedar vacío.")
        self.__name = name
        if surname.strip() == "":
            raise ValueError("El apellido no puede quedar vacío.")
        self.__surname = surname
        if email.strip() == "":
            raise ValueError("El correo electrónico no puede estar vacío.")
        if re.fullmatch(r"[a-zA-Z0-9._]+@[a-zA-Z0-9]+\.[a-zA-Z]+", email) is None:
            """Módulo regex para comprobar el formato del email (xxx@xxx.xxx)"""
            raise ValueError("El formato de correo electrónico es incorrecto.")
        self.__email = email
        self.password = password
        self.__created_at = created_at

    """Métodos Getters."""
    @property
    def id(self):
        return self.__id

    @property
    def username(self):
        return self.__username

    @property
    def name(self):
        return self.__name

    @property
    def surname(self):
        return self.__surname

    @property
    def email(self):
        return self.__email

    @property
    def password(self):
        return self.__password

    @property
    def created_at(self):
        return self.__created_at
    
    """Métodos setters."""
    @username.setter
    def username(self, new_username):
        if new_username.strip() == "":
            raise ValueError("El nuevo nombre no puede quedar vacío.")
        self.__username = new_username


    @password.setter
    def password(self, new_password):
        if new_password.strip() == "":
            raise ValueError("La nueva contraseña no puede quedar vacía.")
        self.__password = new_password



class Follows:

    """Clase que representa la relación entre un usuario y los artistas que sigue."""

    def __init__(self, id, id_user, id_artist):
        """Constructor de la clase Follows."""
        self.__id = id
        self.__id_user = id_user
        self.__id_artist = id_artist

    """Métodos getters."""
    @property
    def id(self):
        return self.__id

    @property
    def user(self):
        return self.__id_user

    @property
    def artist(self):
        return self.__id_artist



class Playlist:

    """Clase que representa una lista de reproducción."""

    def __init__(self, id, name, created_at, id_user):
        """Constructor de la clase Playlist."""
        self.__id = id
        self.name = name
        self.__created_at = created_at
        self.__id_user = id_user


    """Métodos getters."""
    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @property
    def created_at(self):
        return self.__created_at

    @property
    def user(self):
        return self.__id_user
    
    """Método setter para el nombre de la Playlist."""
    @name.setter
    def name(self, new_name):
        self.validate_name(new_name)
        self.__name = new_name

    """Métodos validadores."""
    @staticmethod
    def validate_name(name):
        if isinstance(name, str) == False:
            raise TypeError("El nombre de la playlist debe ser texto.")
        if name.strip() == "":
            raise ValueError("El nombre de la playlist no puede estar vacío.")


class PlaylistSong:

    """Clase que representa la relación entre una playlist y las canciones que contiene."""

    def __init__(self, id, id_song, position, id_playlist):
        """Constructor de la clase PlaylistSong."""
        self.__id = id
        self.__id_song = id_song
        self.position = position
        self.__id_playlist = id_playlist


    """Métodos Getters."""
    @property
    def id(self):
        return self.__id

    @property
    def song(self):
        return self.__id_song

    @property
    def position(self):
        return self.__position

    @property
    def playlist(self):
        return self.__id_playlist
    
    """Método setter para la posición de una canción dentro de la Playlist."""
    @position.setter
    def position(self, new_position):
        self.validate_position(new_position)
        self.__position = new_position

    """Método validador."""
    @staticmethod
    def validate_position(position):
        if isinstance(position, int) == False:
            raise TypeError("La posición debe ser un número entero.")
        if position < 1:
            raise ValueError("La posición debe ser mayor que 0.")



class History:

    """Clase que representa el historial de escucha de un usuario."""

    def __init__(self, id, id_user, id_song, played_at):
        """Constructor de la clase History."""
        self.__id = id
        self.__id_user = id_user
        self.__id_song = id_song
        self.__played_at = played_at


    """Métodos getters."""
    @property
    def id(self):
        return self.__id

    @property
    def user(self):
        return self.__id_user

    @property
    def song(self):
        return self.__id_song

    @property
    def played_at(self):
        return self.__played_at



class SongList:

    """Clase que representa la lista completa de canciones que hay en catálogo."""

    def __init__(self):
        """Constructor de la clase SongList."""
        self.__songs = []

    def add_song(self, new_song):
        """Método para añadir canciones al catálogo."""
        if isinstance(new_song, Song) == False:
            raise TypeError("El elemento a añadir debe ser una canción.")
        for song in self.__songs:
            if song.id == new_song.id:
                raise ValueError("La canción no puede estar repetida.")
        self.__songs.append(new_song)

    def remove_song(self, song_to_remove):
        """Método para eliminar canciones del catálogo."""
        if isinstance(song_to_remove, Song) == False:
            raise TypeError("El elemento a eliminar debe ser una canción.")
        for song in self.__songs:
            if song.id == song_to_remove.id:
                self.__songs.remove(song)
                return "Canción eliminada con éxito."
        raise NonExistentSongError("No se ha encontrado la canción a eliminar.")

    def search_song_title(self, search):
        """Método para buscar una canción por su nombre."""
        result = []
        for song in self.__songs:
            if search.lower() in song.title.lower():
                result.append(song)
        return result

    def search_song_artist(self, search):
        """Método para buscar una canción por los artistas que la poseen."""
        result = []
        for song in self.__songs:
            for artist in song.artists:
                if search.lower() in artist.name.lower():
                    result.append(song)
                    break
        return result

    def search_song_album(self, search):
        """Método para buscar canciones por su álbum."""
        result = []
        for song in self.__songs:
            if search.lower() in song.album.title.lower():
                result.append(song)
        return result

    def sort_songs_title(self):
        """Método para ordenar el catálogo de canciones por nombre."""
        return sorted(self.__songs, key=lambda song:song.title)

    def sort_songs_title_reverse(self):
            """Método para ordenar el catálogo de canciones por nombre de forma descendente."""
            return sorted(self.__songs, key=lambda song:song.title, reverse = True)

    def sort_songs_duration(self):
        """Método para ordenar el catálogo de canciones por duración."""
        return sorted(self.__songs, key = lambda song:song.duration)

    def sort_songs_duration_reverse(self):
            """Método para ordenar el catálogo de canciones por duración de forma descendente."""
            return sorted(self.__songs, key = lambda song:song.duration, reverse = True)

    def sort_songs_album(self):
        """Método para ordenar el catálogo de canciones por nombre del álbum."""
        return sorted(self.__songs, key = lambda song:song.album.title)

    def sort_songs_album_reverse(self):
            """Método para ordenar el catálogo de canciones por nombre del álbum de forma descendente."""
            return sorted(self.__songs, key = lambda song:song.album.title, reverse = True)

    def sort_songs_artist(self):
        """Método para ordenar el catálogo de canciones por nombre del artista principal."""
        return sorted(self.__songs, key = lambda song:song.artists[0].name)

    def sort_songs_artist_reverse(self):
            """Método para ordenar el catálogo de canciones por nombre del artista principal de forma descendente."""
            return sorted(self.__songs, key = lambda song:song.artists[0].name, reverse = True)




class UserManagement:

    """Clase que implementa los métodos para gestionar los usuarios."""

    def __init__(self):
        """Constructor de la clase UserManagement."""
        self.__users = []


    @property
    def users(self):
        return self.__users

    def register_user(self, new_user):
        """Método para incluir usuarios a la lista."""
        if isinstance(new_user, Profile) == False:
            raise TypeError("El elemento a introducir debe ser un usuario de clase Profile.")
        for user in self.__users:
            if user.id == new_user.id:
                raise RepeatedUserError("El id del usuario no está disponible.")
            if user.username.lower() == new_user.username.lower():
                raise RepeatedUserError("El username no está disponible.")
            if user.email.lower() == new_user.email.lower():
                raise RepeatedUserError("El email no está disponible.")
        self.__users.append(new_user)


    def change_username(self, new_username, actual_user):
        """Método para cambiar el nombre de usuario."""
        if isinstance(actual_user, Profile) == False:
            raise TypeError("El elemento introducido no es de clase Profile.")
        if actual_user not in self.__users:
            raise NonExistentUserError("El usuario no ha sido encontrado.")
        for user in self.__users:
            if user.id != actual_user.id:
                if user.username.lower() == new_username.lower():
                    raise RepeatedUserError("El username no está disponible.")
        actual_user.username = new_username
            

    


    

        

        

    
        