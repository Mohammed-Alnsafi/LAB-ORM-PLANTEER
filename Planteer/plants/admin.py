from django.contrib import admin
from .models import Plant, Comment, Country


class PlantAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_edible", "created_at")
    list_filter = ("category", "is_edible")
    filter_horizontal = ("countries",)


class CommentAdmin(admin.ModelAdmin):
    list_display = ("full_name", "plant", "created_at")
    list_filter = ("plant",)


admin.site.register(Plant, PlantAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Country)
