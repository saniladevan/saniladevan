from django.db import models
from django.contrib.auth.models import User





class Asset(models.Model):

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Assigned', 'Assigned'),
        ('Repair', 'Repair'),
    ]

    name = models.CharField(max_length=100)
    asset_type = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    purchase_date = models.DateField()

    def __str__(self):
        return self.name


class InventoryItem(models.Model):

    item_type = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    threshold = models.PositiveIntegerField()

    def __str__(self):
        return self.item_type


class Assignment(models.Model):

    asset = models.ForeignKey(Asset, on_delete=models.CASCADE)
    employee = models.ForeignKey(User, on_delete=models.CASCADE)
    date_assigned = models.DateField()
    date_returned = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.asset.name} - {self.employee.username}"


class RepairTicket(models.Model):

    STATUS = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    asset = models.ForeignKey(Asset, on_delete=models.CASCADE)
    issue = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default='Pending')
    assigned_technician = models.CharField(max_length=100)

    def __str__(self):
        return self.asset.name