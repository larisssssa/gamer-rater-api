from django.db import models
from django.contrib.auth.models import User


class Game(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="games_created"
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    designer = models.CharField(max_length=200)
    release_year = models.IntegerField()
    player_count = models.IntegerField()
    est_play_time = models.IntegerField()
    categories = models.ManyToManyField("Category")
