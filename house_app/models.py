from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField



class UserProfile(AbstractUser):
    username = models.CharField(max_length=30, unique=True)
    phone_number = PhoneNumberField()
    RoleChoices = (
    ('seller', 'seller'),
    ('buyer', 'buyer')
    )
    role = models.CharField(max_length=20, choices=RoleChoices, default='buyer')
    date_registered = models.DateField(auto_now_add=True)

    def str(self):
        return f'{self.first_name}, {self.last_name}'

class Region(models.Model):
    region_name = models.CharField(max_length=30)

class City(models.Model):
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='region_city')
    city_name = models.CharField(max_length=30)

class District(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='city_district')
    district_name = models.CharField(max_length=40)

class Property(models.Model):
    title = models.TextField()
    description = models.TextField()
    PropertyChoices = (
    ('Communal apartment', 'Communal apartment'),
    ('Penthouse', 'Penthouse'),
    ('Studio apartment', 'Studio apartment'),
    ('Room', 'Room'),
    ('Apartment', 'Apartment'),
    ('Villa', 'Villa'),
    ('Cottage', 'Cottage'),
    ('Country house', 'Country house'),
    ('House', 'House'),
    )
    property_type = models.CharField(max_length=50, choices=PropertyChoices, default='Apartment')
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='region_property')
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='property_city')
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='property_district')
    address_name = models.CharField(max_length=60)
    area = models.DecimalField(decimal_places=2, max_digits=10)
    price = models.PositiveIntegerField(default=0)
    room_number = models.IntegerField()
    floor = models.IntegerField()
    total_floors = models.IntegerField()
    ConditionalChoices = (
    ('Euro renovation', 'Euro renovation'),
    ('Needs renovation', 'Needs renovation'),
    ('Designer renovation', 'Designer renovation'),
    ('Luxury', 'Luxury'),
    ('After renovation', 'After renovation'),
    ('In good condition', 'In good condition')
    )
    conditional = models.CharField(max_length=50, choices=ConditionalChoices)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_property')
    documents = models.FileField(upload_to='')


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='image_property')
    image = models.ImageField(upload_to='property_image')

class Review(models.Model):
    author = models.TextField()
    seller = models.TextField()
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()