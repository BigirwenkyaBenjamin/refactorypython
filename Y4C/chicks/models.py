from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser

# Custom user profile extending Django's AbstractUser
class Userprofile(AbstractUser):
    is_salesagent = models.BooleanField(default=False)
    is_manager = models.BooleanField(default=False)
    phone = models.CharField(max_length=50, unique=True)
    title = models.CharField(max_length=30)

    def __str__(self):
        return str(self.username)

    class Meta:
        db_table = "farmer_users"
        verbose_name = "User"
        verbose_name_plural = "Users"


class Stock(models.Model):
    CHICK_TYPE_CHOICES = [
        ('Broiler', 'Broiler'),
        ('Layer', 'Layer')
    ]
    CHICK_BREED_CHOICES = [
        ('Local', 'Local'),
        ('Exotic', 'Exotic')
    ]

    batch_name = models.CharField(max_length=255, unique=True)
    quantity = models.PositiveIntegerField()
    date_added = models.DateField(auto_now_add=True)
    chick_type = models.CharField(max_length=20, choices=CHICK_TYPE_CHOICES)
    chick_breed = models.CharField(max_length=20, choices=CHICK_BREED_CHOICES)
    price = models.PositiveIntegerField()
    registered_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True
    )
    chicks_age = models.PositiveIntegerField()

    def __str__(self):
        return self.batch_name


class Feedstock(models.Model):
    FEEDS_TYPE_CHOICES = [
        ('Starter Feeds', 'Starter Feeds'),
        ('Grower Feeds', 'Grower Feeds'),
        ('Layer Feeds', 'Layer Feeds'),
        ('Broiler Feeds', 'Broiler Feeds')
    ]
    FEEDS_BRAND_CHOICES = [
        ('Unga Millers (U) Ltd', 'Unga Millers (U) Ltd'),
        ('Ugachick Poultry Breeders Ltd', 'Ugachick Poultry Breeders Ltd'),
        ('Kaffiika Animal Feeds', 'Kaffiika Animal Feeds'),
        ('Biyinzika Poultry International Limited', 'Biyinzika Poultry International Limited')
    ]

    feeds_name = models.CharField(max_length=50)
    quantity = models.PositiveIntegerField()
    unit_price = models.PositiveIntegerField()
    cost_price = models.PositiveIntegerField()
    feeds_type = models.CharField(max_length=30, choices=FEEDS_TYPE_CHOICES)
    feeds_brand = models.CharField(max_length=50, choices=FEEDS_BRAND_CHOICES)
    feeds_supplier = models.CharField(max_length=50)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.feeds_name


class Farmer(models.Model):
    FARMER_TYPE_CHOICES = [
        ('Starter', 'Starter'),
        ('Returning', 'Returning')
    ]
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female')
    ]

    fullname = models.CharField(max_length=50)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True)
    nin = models.CharField(max_length=30, unique=True)
    recommender_name = models.CharField(max_length=50)
    recommender_nin = models.CharField(max_length=30)
    tel_number = models.CharField(max_length=15)
    dob = models.DateField()
    farmer_type = models.CharField(max_length=15, choices=FARMER_TYPE_CHOICES)
    # id_image = models.ImageField(upload_to='id_uploads/', blank=True, null=True)

    def __str__(self):
        return self.fullname

    @property
    def age(self):
        from datetime import date
        today = date.today()
        return today.year - self.dob.year - ((today.month, today.day) < (self.dob.month, self.dob.day))


class Request(models.Model):
    CHICK_TYPE_CHOICES = [
        ('Broiler', 'Broiler'),
        ('Layer', 'Layer')
    ]
    CHICK_BREED_CHOICES = [
        ('Local', 'Local'),
        ('Exotic', 'Exotic')
    ]
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Delivered', 'Delivered')
    ]

    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    chick_type = models.CharField(max_length=20, choices=CHICK_TYPE_CHOICES)
    chick_breed = models.CharField(max_length=20, choices=CHICK_BREED_CHOICES)
    quantity = models.PositiveIntegerField()
    delivery_address = models.CharField(max_length=255)
    date_requested = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.farmer.fullname} - {self.chick_type} ({self.status})"
