from django.contrib import admin
from .models import Car, CarImage, Brand


class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('make', 'brand', 'model', 'year', 'price')
    prepopulated_fields = {'slug': ('make', 'model', 'year')}
    inlines = [CarImageInline]
    list_filter = ('brand', 'year')


@admin.register(CarImage)
class CarImageAdmin(admin.ModelAdmin):
    list_display = ('car', 'caption', 'order')
