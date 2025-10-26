from django.contrib import admin  # <-- this line is required
from .models import LearningJourney, AboutMe

# Register your models here.
admin.site.register(LearningJourney)
admin.site.register(AboutMe)

