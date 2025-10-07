from django.urls import path
from . import views


urlpatterns = [
    path('', views.gamelist, name='gamelist'),
    path('add', views.fgame, name="add_game"),
    path('register', views.Register, name='register'),
    path('login', views.log_in, name='login'),
    path('logout', views.log_out, name='logout'),
    path('game/<int:id>', views.gameid, name='gameid'),
]