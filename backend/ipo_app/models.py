from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('public', 'Public User'),
        ('admin', 'Administrator'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='public')
    
    def is_admin(self):
        return self.role == 'admin'
    
    def __str__(self):
        return f"{self.user} - {self.role}"


class IPO(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('listed', 'Listed'),
    ]
    company_name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='logos/')
    price_band = models.CharField(max_length=100)
    open_date = models.DateField()
    close_date = models.DateField()
    issue_size = models.CharField(max_length=100)
    issue_type = models.CharField(max_length=100)
    listing_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    ipo_price = models.FloatField(null=True, blank=True)
    listing_price = models.FloatField(null=True, blank=True)
    current_market_price = models.FloatField(null=True, blank=True)
    rhp_pdf = models.FileField(upload_to='docs/', null=True, blank=True)
    drhp_pdf = models.FileField(upload_to='docs/', null=True, blank=True)

    @property
    def listing_gain(self):
        if self.ipo_price and self.listing_price:
            # Type ignore comments to suppress linter warnings
            return round(((self.listing_price - self.ipo_price) / self.ipo_price) * 100, 2)  # type: ignore
        return None

    @property
    def current_return(self):
        if self.ipo_price and self.current_market_price:
            # Type ignore comments to suppress linter warnings
            return round(((self.current_market_price - self.ipo_price) / self.ipo_price) * 100, 2)  # type: ignore
        return None

    def __str__(self):
        return str(self.company_name)