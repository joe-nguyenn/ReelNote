from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import MovieForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Movie
from django.views.decorators.http import require_POST

@login_required
def dashboard(request):
    movies = Movie.objects.filter(user=request.user)

    return render(request, 'movies/dashboard.html', {
        'movies': movies
    })
        


def add_movie(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)

        if form.is_valid():
            movie = form.save(commit=False)
            movie.user = request.user
            movie.save()
            return redirect('dashboard')
    else:
        form = MovieForm()

    return render(request, 'movies/add_movie.html', {'form': form})



def registration(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/registration.html', {'form': form})



@login_required
def movie_details(request, movie_id):
    movie = get_object_or_404(
    Movie,
    id=movie_id,
    user=request.user
    )

    return render(request, 'movies/movie_details.html', {'movie': movie})

@login_required
def edit_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id, user=request.user)
    form = MovieForm(instance=movie)

    if request.method == 'POST':
        form = MovieForm(instance=movie, data=request.POST)

        if form.is_valid():
            form.save()
            return redirect('movie_details', movie_id=movie.id)

    return render(request, 'movies/edit_movie.html', {'form': form, 'movie': movie})



@login_required
@require_POST
def delete_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id, user=request.user)
    movie.delete() 
    return redirect('dashboard')

