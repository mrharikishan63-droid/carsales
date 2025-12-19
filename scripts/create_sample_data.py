# Run with: python manage.py shell < scripts/create_sample_data.py
from inventory.models import Car, Brand

# create brands
for name, slug in (('Toyota','toyota'),('Honda','honda'),('Ford','ford')):
    Brand.objects.get_or_create(name=name, slug=slug)

if not Car.objects.filter(slug='toyota-corolla-2020').exists():
    toyota = Brand.objects.get(slug='toyota')
    car = Car.objects.create(
        make='Toyota',
        brand=toyota,
        model='Corolla',
        year=2020,
        price=19500.00,
        description='A reliable compact sedan with good fuel economy.',
        mileage=35000,
        engine='1.8L 4-cyl',
        transmission='Automatic',
        fuel_type='Petrol',
        color='Silver',
        slug='toyota-corolla-2020'
    )
    print('Created sample car:', car)
else:
    print('Sample car already exists')
