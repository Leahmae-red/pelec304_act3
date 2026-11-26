from django.db import models


class MakeupProduct(models.Model):
    CATEGORY_CHOICES = [
        ("lips", "Lips"),
        ("face", "Face"),
        ("eyes", "Eyes"),
        ("brows", "Brows"),
        ("cheeks", "Cheeks"),
        ("tools", "Brushes & Tools"),
    ]

    FINISH_CHOICES = [
        ("matte", "Matte"),
        ("dewy", "Dewy / Radiant"),
        ("satin", "Satin"),
        ("glossy", "Glossy"),
        ("shimmer", "Shimmer / Glitter"),
        ("natural", "Natural"),
    ]

    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="lips")
    shade = models.CharField(max_length=100, blank=True)
    finish = models.CharField(max_length=30, choices=FINISH_CHOICES, default="natural")
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.brand} - {self.name} ({self.shade})"