from django.contrib import admin

# Register your models here
from .models import User, Points, Pointtransaction, Notification

admin.site.register(User)
admin.site.register(Points)
admin.site.register(Pointtransaction)
admin.site.register(Notification)
