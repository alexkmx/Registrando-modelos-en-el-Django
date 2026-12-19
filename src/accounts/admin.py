from django.contrib import admin
from .models import User, GuestEmail
# Register your models here.

admin.site.register(User)
admin.site.register(GuestEmail)
