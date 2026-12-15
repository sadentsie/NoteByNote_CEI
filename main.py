from models import Song

cancion_prueba = Song(1, "Sorrow", 0, 1, 1, "sorrow.mp3", "Flyleaf")

print(f"El título de la canción es {cancion_prueba.title}")

cancion_prueba.title = ""

print(f"El nuevo título de la canción es {cancion_prueba.title}")
