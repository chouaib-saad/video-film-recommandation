from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from .models import *
from .forms import MovieForm, ReviewForm
from django.db.models import Avg
from django.contrib.auth.models import User
from django.core.paginator import Paginator

# Create your views here.

def landing(request):
    return render(request, "landing/index.html")

def home(request):
    query = request.GET.get("title")
    genre_id = request.GET.get("genre")
    allMovies = None
    if query:
        allMovies = Movie.objects.filter(name__contains=query)
    elif genre_id:
        allMovies = Movie.objects.filter(genres__id=genre_id)
    else:
        allMovies = Movie.objects.all() # select * from movie
    paginator = Paginator(allMovies, per_page=6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    genres = Genre.objects.all()

    # Calculate average rating for each movie in the page
    for movie in page_obj:
        movie.avg_rating = movie.averageRating

    context = {
        "movies": page_obj,
        "genres": genres,
        "selected_genre": int(genre_id) if genre_id else None,
    }

    return render(request, 'main/index.html', context)

# detail page
def detail(request, id):
    movie = Movie.objects.get(id=id)
    reviews = Review.objects.filter(movie=id).order_by('-id')


    average = reviews.aggregate(Avg("rating"))["rating__avg"]
    if average == None:
        average = 0
    average = round(average, 2)
    context = {
        "movie": movie,
        "reviews": reviews,
        "average": average,

    }
    return render(request, 'main/details.html', context)

# def main(request):
#     return render(request, 'base.html')

#add movies to the database
def add_movies(request):
    if request.user.is_authenticated:
        submitted = False
        if request.method == "POST":
            form = MovieForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                return HttpResponseRedirect('/addmovies?submitted=True')
        else:
            form = MovieForm()
            if 'submitted' in request.GET:
                submitted = True
        return render(request, 'main/addmovies.html', {"form": form, "controller": "Add Movie", 'submitted':submitted})
    else:
        return HttpResponseRedirect('/home')

def edit_movies(request, id):
    if request.user.is_authenticated:
        if request.user.is_superuser:
            movie = Movie.objects.get(id=id)
            if request.method == "POST":
                form = MovieForm(request.POST, request.FILES, instance=movie)
                if form.is_valid():
                    data = form.save(commit=False)
                    data.save()
                    form.save_m2m()
                    return redirect("main:detail", id)
            else:
                form = MovieForm(instance=movie)
            return render(request, 'main/addmovies.html', {"form": form, "controller": "Edit Movie"})
        else:
            return redirect("main:home")
    else:
        return redirect("accounts:login")

#delete movies
def delete_movies(request, id):
    if request.user.is_authenticated:

        if request.user.is_superuser:
            #get the movie
            movie = Movie.objects.get(id=id)

            #delete the movie
            movie.delete()
            return redirect("main:home")

         #if they are not admin
        else:
            return redirect("main:home")
    #if they are not logged in
    else:
        return redirect("accounts:login")


def add_review(request, id):
    if request.user.is_authenticated:
        movie = Movie.objects.get(id=id)
        if request.method == "POST":
            form = ReviewForm(request.POST)
            if form.is_valid():
                data = form.save(commit=False)
                data.user = request.user
                data.movie = movie
                data.save()
                movie.update_average_rating()
            return redirect("main:detail", id)
        else:
            return redirect("main:detail", id)
    else:
        return redirect("accounts:login")


def edit_review(request, movie_id, review_id):
    if request.user.is_authenticated:
        movie = Movie.objects.get(id=movie_id)
        review = Review.objects.get(movie=movie, id=review_id)
        if request.user == review.user:
            if request.method == "POST":
                form = ReviewForm(request.POST, instance=review)
                if form.is_valid():
                    data = form.save(commit=False)
                    if (data.rating > 10) or (data.rating < 0):
                        error = "Out of range. Please select rating from 0 to 10."
                        return render(request, 'main/editreview.html', {"error": error, "form":form})
                    else:
                        data.save()
                        movie.update_average_rating()
                        return redirect("main:detail", movie_id)
                else:
                    return render(request, 'main/editreview.html', {"form": form})
            else:
                form = ReviewForm(instance=review)
                return render(request, 'main/editreview.html', {"form": form})
        else:
            return redirect("main:detail", movie_id)
    else:
        return redirect("accounts:login")

#Delete review:
def delete_review(request, movie_id, review_id):
    if request.user.is_authenticated:
        movie = Movie.objects.get(id=movie_id)
        review = Review.objects.get(movie=movie, id=review_id)
        if request.user == review.user:
            review.delete()
            movie.update_average_rating()
        return redirect("main:detail", movie_id)
    else:
        return redirect("accounts:login")

def profile(request):
    if request.user.is_authenticated:
        return render(request, 'main/profile.html', {'user': request.user})
    else:
        return redirect('accounts:login')

def favourites(request):
    # Show all movies marked as favourite by the logged-in user
    if not request.user.is_authenticated:
        return redirect('accounts:login')
    fav_ids = request.session.get('favourites', [])
    movies = Movie.objects.filter(id__in=fav_ids)
    genres = Genre.objects.all()
    # Attach avg_rating for each movie
    for movie in movies:
        movie.avg_rating = movie.averageRating
    return render(request, 'main/favourites.html', { 'movies': movies, 'genres': genres })
