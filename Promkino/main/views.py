from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpRequest
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Category, Movie
from .forms import MovieForm, CategoryForm

# Create your views here.
def home(request: HttpRequest):
    categories = Category.objects.all()
    movies = Movie.objects.all()

    p = Paginator(movies, 2)
    page = p.page(request.GET.get('page', 1))
    context = {
        "categories": categories,
        'page': page
    }

    return render(request, 'main/index.html', context)

@login_required(login_url='home')
@permission_required('main.view_movie')
def detail(request: HttpRequest, movie_id):
    categories = Category.objects.all()
    movie = get_object_or_404(Movie, pk=movie_id)
    context = {
        'categories': categories,
        'movie': movie
    }

    return render(request, 'main/detail.html', context)

def by_category(request: HttpRequest, category_id):
    categories = Category.objects.all()
    movies = Movie.objects.filter(category_id=category_id)
    context = {
        "categories": categories,
        'movies': movies
    }

    return render(request, 'main/index.html',context)

# Category CRUD -----------------------------------------------------
@login_required(login_url='home')
@permission_required('main.add_category')
def category_create(request):
    if request.method =='POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Kategoriya yaratildi!')
            return redirect('home')
    else:
        form = CategoryForm()

    context = {
        'form': form
    }

    return render(request, 'main/category_form.html', context)

@login_required(login_url='home')
@permission_required('main.change_category')
def category_update(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Kategoriya muvaffaqqiyatli o\'zgartirildi!')
            return redirect('home')
    else:
        form = CategoryForm(instance=category)

    context = {
        'form': form,
        'category': category
    }

    return render(request, 'main/category_update.html', context)

@login_required(login_url='home')
@permission_required('main.delete_category')
def category_delete(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    if request.method == 'POST':
        category.delete()
        messages.warning(request, 'Kategoriya o\'chirildi!')
        return redirect('home')
    return render(request, 'main/category_delete.html', {'category': category})
# Category CRUD -----------------------------------------------------
# Movie CRUD -----------------------------------------------------

@login_required(login_url='home')
@permission_required('main.add_movie')
def moive_create(request: HttpRequest):
    if request.method == 'POST':
        form = MovieForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            movie = form.save()
            messages.success(request, 'Movie muvaffaqqiyatli yaratildi!')
            return redirect('home')
    else:
        form = MovieForm()

    context = {
        'form': form
    }

    return render(request, 'main/movie_form.html', context)

@login_required(login_url='home')
@permission_required('main.change_movie')
def movie_update(request: HttpRequest, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        form = MovieForm(data=request.POST, files=request.FILES, instance=movie)
        if form.is_valid():
            form.save()
            messages.success(request, 'Movie muvaffaqqiyatli yaratildi!')
            return redirect('home')
    else:
        form = MovieForm(instance=movie)
    context = {
        'form': form,
        'movie': movie
    }

    return render(request, 'main/movie_update.html', context)

@login_required(login_url='home')
@permission_required('main.delete_movie')
def movie_delete(request: HttpRequest, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        movie.delete()
        messages.warning(request, 'Movie o\'chirildi')
        return redirect('home')
    return render(request, 'main/movie_delete.html', {'movie': movie})
# Movie CRUD -----------------------------------------------------

def search(request:HttpRequest):
    text = request.GET.get('q')
    movies = Movie.objects.filter(
        Q(title_icontains=text)|
        Q(poster_icontains=text)|
        Q(text_icontains=text)
    )
    p = Paginator(movies, 2)
    page = p.page(request.GET.get('page', 1))
    context = {
        'page': page
    }

    return render(request, 'main/index.html', context)