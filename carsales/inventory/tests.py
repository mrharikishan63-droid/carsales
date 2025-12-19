from django.test import TestCase
from django.urls import reverse
from .models import Car, Brand


class CarModelTest(TestCase):
    def test_create_car(self):
        c = Car.objects.create(
            make='Test', model='Car', year=2021, price=10000, slug='test-car-2021'
        )
        self.assertEqual(str(c), 'Test Car (2021)')


class CarListViewTest(TestCase):
    def setUp(self):
        t = Brand.objects.create(name='Toyota', slug='toyota')
        h = Brand.objects.create(name='Honda', slug='honda')
        Car.objects.create(make='Toyota', brand=t, model='Corolla', year=2020, price=19500, slug='t1')
        Car.objects.create(make='Honda', brand=h, model='Civic', year=2019, price=17500, slug='h1')

    def test_search_by_make(self):
        response = self.client.get(reverse('inventory:car_list'), {'q': 'Toyota'})
        self.assertContains(response, 'Toyota')
        self.assertNotContains(response, 'Honda')

    def test_search_by_year(self):
        response = self.client.get(reverse('inventory:car_list'), {'q': '2019'})
        self.assertContains(response, 'Honda')
        self.assertNotContains(response, 'Toyota')

    def test_filter_by_brand(self):
        response = self.client.get(reverse('inventory:car_list'), {'brand': 'honda'})
        self.assertContains(response, 'Honda')
        self.assertNotContains(response, 'Toyota')
