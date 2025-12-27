# type: ignore
from django.utils import timezone
from datetime import date, timedelta
from ipo_app.models import IPO

# Clear existing data
IPO.objects.all().delete()  # type: ignore

# Create sample IPOs
upcoming_ipo = IPO.objects.create(  # type: ignore
    company_name='Tech Innovations Ltd',
    price_band='₹150-170',
    open_date=date(2025, 11, 1),
    close_date=date(2025, 11, 5),
    issue_size='₹2000 Crores',
    issue_type='Equity',
    status='upcoming'
)

ongoing_ipo = IPO.objects.create(  # type: ignore
    company_name='Global Solutions Inc',
    price_band='₹200-220',
    open_date=date(2025, 10, 20),
    close_date=date(2025, 10, 30),
    issue_size='₹3500 Crores',
    issue_type='Equity',
    status='ongoing'
)

listed_ipo = IPO.objects.create(  # type: ignore
    company_name='Future Enterprises',
    price_band='₹100-120',
    open_date=date(2025, 9, 15),
    close_date=date(2025, 9, 25),
    issue_size='₹1500 Crores',
    issue_type='Equity',
    listing_date=date(2025, 10, 5),
    status='listed',
    ipo_price=110.0,
    listing_price=135.0,
    current_market_price=150.0
)

print("Sample IPOs created successfully!")
print(f"Upcoming IPO: {upcoming_ipo}")
print(f"Ongoing IPO: {ongoing_ipo}")
print(f"Listed IPO: {listed_ipo}")
print(f"Listing gain: {listed_ipo.listing_gain}%")
print(f"Current return: {listed_ipo.current_return}%")