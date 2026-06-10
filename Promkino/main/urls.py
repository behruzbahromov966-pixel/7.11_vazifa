from django.urls import path

from .views import (home, detail, by_category, moive_create, movie_delete, movie_update, category_update, category_delete,
                    category_create, search)

urlpatterns = [
    path('search/', search, name="search"),
    path('', home, name='home'),
    path('movies/<int:movie_id>/', detail, name='detail'),
    path('categories/<int:category_id>/', by_category, name='by_category'),
    path('categories/create/', category_create, name='category_create'),
    path('categories/<int:category_id>/update/', category_update, name='category_update'),
    path('categories/<int:category_id>/delete/', category_delete, name='category_delete'),
    path('movies/create/', moive_create, name='movie_create'),
    path('movies/<int:movie_id>/update/', movie_update, name="movie_update"),
    path('movies/<int:movie_id>/delete/', movie_delete, name='movie_delete'),
]