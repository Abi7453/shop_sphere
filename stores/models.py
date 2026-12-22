
# Create your models here.
from django.db import models
from django.conf import settings


class Store(models.Model):
    APPROVAL_STATUS = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]
