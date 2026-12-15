from django.db import models

class Enquiry(models.Model):
    CATEGORY_CHOICES = [
        ("Chocolates & confectionery", "Chocolates & confectionery"),
        ("Biscuits & bakery", "Biscuits & bakery"),
        ("Dry fruits, nuts & seeds", "Dry fruits, nuts & seeds"),
        ("Snacks & savouries", "Snacks & savouries"),
        ("Beverages", "Beverages"),
        ("Instant foods", "Instant foods"),
        ("Multiple categories", "Multiple categories"),
        ("Other", "Other"),
    ]
    name = models.CharField(max_length=150)
    email = models.EmailField()
    company = models.CharField(max_length=180, blank=True)
    country = models.CharField(max_length=120, blank=True)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    quantity = models.CharField(max_length=120, blank=True)
    brands = models.CharField(max_length=250, blank=True)
    message = models.TextField()
    is_contacted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.category} ({self.created_at:%Y-%m-%d})"
