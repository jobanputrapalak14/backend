from django.db import models
from django.contrib.auth.models import User


class Badge(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    bio = models.CharField(max_length=150, blank=True)
    avatar = models.IntegerField(default=1)

    points = models.IntegerField(default=0)
    streak_days = models.IntegerField(default=0)
    groups_count = models.IntegerField(default=0)
    capsules_count = models.IntegerField(default=0)

    badges = models.ManyToManyField(Badge, blank=True)

    def save(self, *args, **kwargs):
        if self.avatar < 1 or self.avatar > 6:
            raise ValueError("Avatar must be between 1 and 6")

        if self.points < 0:
            self.points = 0

        super().save(*args, **kwargs)

    def __str__(self):
        return self.user.username