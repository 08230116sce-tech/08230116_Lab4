from django.db import models


# Migration history and initial migrations expect model names
# `LearningJourney` and `AboutMe`. Use those class names so the
# existing migration files match the model definitions and created
# table names.
class LearningJourney(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title


class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    bio = models.TextField()
    hobbies = models.TextField(blank=True)

    def __str__(self):
        return self.name
