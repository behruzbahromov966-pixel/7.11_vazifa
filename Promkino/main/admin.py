from django.contrib import admin
from .models import Category, Movie

# Register your models here.

admin.site.site_header = 'Promkino'
admin.site.site_title = 'Promkino'

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    list_display_links = ('name',)
    search_fields = ('name',)

admin.site.register(Category, CategoryAdmin)

class MovieAdmin(admin.ModelAdmin):
    list_display =  ('title', 'poster', 'category', 'published', 'created', 'updated')
    list_display_links = ('poster',)
    list_filter = ('title', 'created', 'published')
    list_editable = ('title',)
    search_fields = ('title',)
    fieldsets = [
        (
            'Asosiy',
            {'fields': ['title', 'poster', 'category', 'published']}
        ),
        (
            "Qo'shimcha",
            {"fields": ['text']}
        )
    ]

admin.site.register(Movie, MovieAdmin)