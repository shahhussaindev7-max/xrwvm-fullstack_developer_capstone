from django.contrib import admin
from .models import CarMake, CarModel


# Register your models here.

# CarModelInline class
class CarModelInline(
        admin.StackedInline):  # Or use admin.TabularInline for a compact table
    model = CarModel
    extra = 3  # Shows 3 empty rows by default to add new models

# CarModelAdmin class


class CarModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'car_make', 'type', 'year')
    list_filter = ('type', 'car_make', 'year')
    search_fields = ('name', 'car_make__name')
# CarMakeAdmin class with CarModelInline


class CarMakeAdmin(admin.ModelAdmin):
    inlines = [CarModelInline]
    list_display = ('name', 'description')
    search_fields = ('name',)


# Register models here
admin.site.register(CarMake)
admin.site.register(CarModel)
