from django.db import models
from django.conf import settings  
# Create your models here.

class Shelter(models.Model):
    shelter_name = models.CharField(max_length=150)
    location = models.TextField()
    contact_number = models.CharField(max_length=11)
    email = models.EmailField(unique=True)
    description = models.TextField()
    operating_hours = models.CharField(max_length=100)

    def __str__(self):
        return self.shelter_name

from django.db import models

class Pet(models.Model):
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=50)
    breed = models.CharField(max_length=50)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    size = models.CharField(max_length=20)
    health_status = models.CharField(max_length=100)
    vaccination_status = models.BooleanField()
    description = models.TextField()
    photo = models.ImageField(upload_to="pets/", blank=True, null=True)  # ← changed
    adoption_status = models.CharField(
        max_length=20,
        choices=[
            ("available", "Available"),
            ("pending", "Pending"),
            ("adopted", "Adopted")
        ]
    )
    shelter = models.ForeignKey("Shelter", on_delete=models.CASCADE)

    def __str__(self):
        return self.name





class Request(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,   # ✅ FIXED
        on_delete=models.CASCADE,
        related_name="requests"
    )

    pet = models.ForeignKey(
        Pet,
        on_delete=models.CASCADE,
        related_name="requests"
    )

    request_date = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected')
        ],
        default="pending"
    )

    remarks = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user} → {self.pet} ({self.status})"



class PetCareArticle(models.Model):
    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=[
            ('care', 'Care'),
            ('training', 'Training'),
            ('vaccination', 'Vaccination')
        ]
    )

    content = models.TextField()
    author = models.CharField(max_length=100)
    date_published = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class Campaign(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    organizer = models.CharField(max_length=100)
    shelter = models.ForeignKey("Shelter", on_delete=models.CASCADE)

    
    def __str__(self):
        return self.title


class DonationDrive(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()

    target_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE,
        related_name="donations"
    )

    def __str__(self):
        return self.title


