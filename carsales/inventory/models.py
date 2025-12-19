from django.db import models
from django.urls import reverse


class Brand(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=150, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('inventory:car_list') + f'?brand={self.slug}'


class Car(models.Model):
    make = models.CharField(max_length=100)
    brand = models.ForeignKey(Brand, null=True, blank=True, on_delete=models.SET_NULL, related_name='cars')
    model = models.CharField(max_length=100)
    year = models.PositiveSmallIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    mileage = models.PositiveIntegerField(null=True, blank=True)
    engine = models.CharField(max_length=100, blank=True)
    transmission = models.CharField(max_length=50, blank=True)
    fuel_type = models.CharField(max_length=50, blank=True)
    color = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(max_length=200, unique=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        if self.brand:
            return f"{self.brand.name} {self.model} ({self.year})"
        return f"{self.make} {self.model} ({self.year})"

    def get_absolute_url(self):
        return reverse('inventory:car_detail', args=[self.slug])


class CarImage(models.Model):
    car = models.ForeignKey(Car, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='cars/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Image for {self.car} ({self.caption})"
