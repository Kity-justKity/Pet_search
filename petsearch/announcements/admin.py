from django.contrib import admin
from .models import AnimalSpecies, Breed, Announcement, Photo, BookmarkAnnouncement

admin.site.register(AnimalSpecies)
admin.site.register(Breed)
admin.site.register(Announcement)
admin.site.register(Photo)
admin.site.register(BookmarkAnnouncement)
