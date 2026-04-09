from django.db import models
from django.contrib.auth.models import User
from .game import Game


class GamePicture(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    image = models.ImageField()
    date_added = models.DateField(auto_now_add=True)
