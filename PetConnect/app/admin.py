from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Pet)
admin.site.register(Shelter)
admin.site.register(Request)
admin.site.register(PetCareArticle)
admin.site.register(Campaign)
admin.site.register(DonationDrive)

