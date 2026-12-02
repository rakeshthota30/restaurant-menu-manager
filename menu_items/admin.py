
from django.contrib import admin
from .models import Food


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'category',
        'food_type',
        'price',
        'is_available',
        'created_at',
    )

    list_filter = (
        'category',
        'food_type',
        'is_available',
    )

    search_fields = (
        'name',
        'description',
    )

    list_editable = (
        'price',
        'is_available',
    )

    ordering = ('-created_at',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )
