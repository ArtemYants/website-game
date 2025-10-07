from django.contrib import admin

# Register your models here.

from .models import games, Publisher
admin.site.register(games)
admin.site.register(Publisher)

