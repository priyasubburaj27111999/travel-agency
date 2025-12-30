from django.db import models


class Package(models.Model):
    CATEGORY_CHOICES = (
        ('india', 'India'),
        ('international', 'International'),
        ('honeymoon', 'Honeymoon'),
    )

    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    price = models.IntegerField()
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='packages/', null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Accommodation(models.Model):
    TYPE_CHOICES = [
        ('Hotel', 'Hotel'),
        ('Resort', 'Resort'),
        ('Villa', 'Villa'),
    ]

    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    date = models.DateField()
    guests = models.IntegerField()
    package = models.ForeignKey(Package, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Tour(models.Model):
    title = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    description = models.TextField()
    price = models.IntegerField()
    image = models.ImageField(upload_to='tours/', null=True, blank=True)

    def __str__(self):
        return self.title
