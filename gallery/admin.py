from django.contrib import admin
from gallery.models import Photograph

class ListingPhotographs(admin.ModelAdmin):
    list_display = ("id", "name", "subtitle", "photograph_date","published")
    list_display_links = ("id", "name")
    search_fields = ("name",)
    list_filter = ("category", "user")
    list_editable = ("published",)
    list_per_page = 10

admin.site.register(Photograph, ListingPhotographs)