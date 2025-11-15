from django.contrib import admin
from .models import Client, Handler, CollectionDay, Operator, Number

admin.site.register(Client)
admin.site.register(Handler)
admin.site.register(CollectionDay)
admin.site.register(Operator)
admin.site.register(Number)
