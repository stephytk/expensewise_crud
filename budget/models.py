from django.db import models
from django.contrib.auth.models import User

# django>cntrib>auth>models > [AbstractBaseUser,AbstractUser,User]

class Expense(models.Model):

    CATEGORY_CHOICES = (
        ("food", "Food"),
        ("travel", "Travel"),
        ("shopping", "Shopping"),
        ("bills", "Bills"),
        ("health", "Health"),
        ("other", "Other"),
    )

    PAYMENT_CHOICES = (
        ("cash", "Cash"),
        ("upi", "UPI"),
        ("card", "Card"),
    )

    PRIORITY_OPTIONS=(
        ("need","need"),
        ("want","want")
    )

    title = models.CharField(max_length=200)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES)

    owner = models.ForeignKey(User,on_delete=models.CASCADE)

    priority = models.CharField(max_length=200,choices=PRIORITY_OPTIONS,default="need")

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.title} - {self.amount}"