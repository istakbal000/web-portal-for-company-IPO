from django.core.management.base import BaseCommand
from datetime import date
from ipo_app.models import IPO

class Command(BaseCommand):
    help = 'Populate database with sample IPO data'

    def handle(self, *args, **options):
        # Clear existing data
        IPO.objects.all().delete()

        # Create sample IPOs
        upcoming_ipo = IPO.objects.create(
            company_name='Tech Innovations Ltd',
            price_band='₹150-170',
            open_date=date(2025, 11, 1),
            close_date=date(2025, 11, 5),
            issue_size='₹2000 Crores',
            issue_type='Equity',
            status='upcoming'
        )

        ongoing_ipo = IPO.objects.create(
            company_name='Global Solutions Inc',
            price_band='₹200-220',
            open_date=date(2025, 10, 20),
            close_date=date(2025, 10, 30),
            issue_size='₹3500 Crores',
            issue_type='Equity',
            status='ongoing'
        )

        listed_ipo = IPO.objects.create(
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

        self.stdout.write(
            self.style.SUCCESS('Successfully created sample IPOs')
        )
        self.stdout.write(f"Upcoming IPO: {upcoming_ipo}")
        self.stdout.write(f"Ongoing IPO: {ongoing_ipo}")
        self.stdout.write(f"Listed IPO: {listed_ipo}")
        self.stdout.write(f"Listing gain: {listed_ipo.listing_gain}%")
        self.stdout.write(f"Current return: {listed_ipo.current_return}%")