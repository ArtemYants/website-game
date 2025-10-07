from django.shortcuts import render, redirect, get_object_or_404
from .forms import game_form, register
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate, logout
from django.core.paginator import Paginator
# Create your views here.
from .models import games

def gamelist(request):
    if not request.user.is_authenticated:
        return redirect("login")
    user_games = games.objects.filter(user = request.user)
    pag = Paginator(user_games, 10)
    page_number = request.GET.get("page")
    page_object = pag.get_page(page_number)
    return render(request, "game/t1.html", {'title': "games", "page_object": page_object})

def fgame(request):
    if not request.user.is_authenticated:
        return redirect("login")
    if request.method == "POST":
        form = game_form(request.POST)
        if form.is_valid() == True:
            game = form.save(commit=False)
            game.user=request.user
            form.save()
            return redirect('gamelist')
        
    else:
        form = game_form()
    
    return render(request, "game/fgame.html", {"form": form})

def Register(request):
    if request.method == "POST":
        form = register(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('gamelist')
    else:
        form = register()
    return(render(request, 'registration/register.html', {"form": form}))

def log_in(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid() == True:
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            verify = authenticate(request, username = username, password = password)
            if verify is not None:
                login(request, verify)
                return redirect("gamelist")
    else:
        form = AuthenticationForm()
    return(render(request, 'registration/login.html', {"form": form}))

def log_out(request):
    logout(request)
    return redirect('gamelist')

def gameid(request, id):
    d = get_object_or_404(games, id = id)
    context = {
        "game": d,
        "title": 'details',
    }
    return render(request, "game/game_details.html", context)