from django.views.generic import ListView, DetailView
from django.db import models
from .models import Car, Brand


class CarListView(ListView):
    model = Car
    template_name = 'inventory/car_list.html'
    context_object_name = 'cars'
    paginate_by = 12

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(models.Q(make__icontains=q) | models.Q(model__icontains=q) | models.Q(year__icontains=q))
        brand = self.request.GET.get('brand')
        if brand:
            qs = qs.filter(brand__slug=brand)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['brands'] = Brand.objects.all()
        ctx['current_brand'] = self.request.GET.get('brand')
        return ctx


class CarDetailView(DetailView):
    model = Car
    template_name = 'inventory/car_detail.html'
    context_object_name = 'car'
