from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name='Nomi')

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}, Name: {self.name}"

    class Meta:
        verbose_name = 'Kategoriya'
        verbose_name_plural = 'Kategoriyalar'

class Movie(models.Model):
    title = models.CharField(max_length=250, verbose_name='Kino nomi')
    text = models.TextField(verbose_name='Kino haqida', null=True, blank=True)
    poster = models.ImageField(upload_to='images/', null=True, blank=True, verbose_name='Poster',
                               validators=[FileExtensionValidator(allowed_extensions=['jpg', 'png'],
                                                                  message="Only jpg and png allowed!!!")])
    video = models.FileField(upload_to='videos/', null=True, blank=True, verbose_name='Video',
                             validators=[FileExtensionValidator(allowed_extensions=['avi', 'mp4'],
                                                                message='Only avi and mp4 formats is allowed!!!')])
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Kategoriyasi')
    published = models.BooleanField(default=True, verbose_name='Chop etilgan')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Yaratilgan vaqti')
    updated = models.DateTimeField(auto_now=True, verbose_name='Yangilangan vaqti')

    def __str__(self):
        return self.title

    def __repr__(self):
        return (f"Pk: {self.pk}, Title: {self.title}, Poster: {self.poster}, Video: {self.video}"
                f"Category: {self.category}, Published: {self.published}, Created: {self.created}"
                f"Updated: {self.updated}, Text: {self.text}")

    class Meta:
        verbose_name = 'Kino'
        verbose_name_plural = 'Kinolar'