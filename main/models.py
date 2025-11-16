from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    # fields for the movie table
    name = models.CharField(max_length=300)
    averageRating = models.FloatField(default=0)
    description = models.CharField(max_length=1000, null=True, default=None)
    genres = models.ManyToManyField(Genre, blank=True)
    image_upload = models.ImageField(upload_to='movies/', blank=True, null=True)
    release_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name

    def __unicode__(self):
        return self.name

    def update_average_rating(self):
        from django.db.models import Avg
        avg = self.review_set.aggregate(Avg('rating'))['rating__avg']
        if avg is None:
            avg = 0
        self.averageRating = round(avg, 2)
        self.save(update_fields=['averageRating'])

class Review(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField(max_length=100000)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.user.username
