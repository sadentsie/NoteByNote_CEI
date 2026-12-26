"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from catalog.views import catalog, register, login_user, logout_user, create_playlist, show_playlist, add_song_to_playlist, playlist_detail, remove_song_from_playlist, delete_playlist

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', catalog),
    path('register/', register),
    path('login_user/', login_user),
    path('logout_user/', logout_user),
    path('create_playlist/', create_playlist),
    path('my_playlists/', show_playlist),
    path('add_song_to_playlist/<uuid:song_id>/', add_song_to_playlist),
    path('playlist_detail/<uuid:playlist_id>/', playlist_detail),
    path('remove_song_from_playlist/<uuid:playlist_song_id>/', remove_song_from_playlist),
    path('delete_playlist/<uuid:playlist_id>/', delete_playlist)
]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)

