from django.core.management.base import BaseCommand
from ads.models import Advertiser, Campaign, Ad, AdSlot, Booking, Metrics

class Command(BaseCommand):
    help = "Seed database with sample Campaign Manager data"

    def handle(self, *args, **options):
        Metrics.objects.all().delete()
        Booking.objects.all().delete()
        AdSlot.objects.all().delete()
        Ad.objects.all().delete()
        Campaign.objects.all().delete()
        Advertiser.objects.all().delete()

        adv1 = Advertiser.objects.create(name="Acme Corp", email="ads@acme.com", billing_info="ACME-123-BILLING")
        adv2 = Advertiser.objects.create(name="Marvel Studios", email="marketing@marvel.com", billing_info="MARVEL-456-BILLING")
        adv3 = Advertiser.objects.create(name="ESPN Sports", email="ads@espn.com", billing_info="ESPN-789-BILLING")

        camp1 = Campaign.objects.create(advertiser=adv1, name="Holiday Specials 2025", start_date="2025-10-01", end_date="2025-12-31", status="Active")
        camp2 = Campaign.objects.create(advertiser=adv2, name="Avengers Launch Promo", start_date="2025-09-15", end_date="2025-10-15", status="Draft")
        camp3 = Campaign.objects.create(advertiser=adv3, name="ESPN Fall Sports Blitz", start_date="2025-09-01", end_date="2025-11-30", status="Active")

        ad1 = Ad.objects.create(campaign=camp1, creative_url="https://cdn.disney.com/ads/acme1.mp4", format="video", target_audience={"age_range":"18-35","location":"USA","device":"Mobile"}, budget=5000)
        ad2 = Ad.objects.create(campaign=camp2, creative_url="https://cdn.disney.com/ads/avengers.jpg", format="image", target_audience={"age_range":"13-50","location":"Global","device":"All"}, budget=20000)
        ad3 = Ad.objects.create(campaign=camp3, creative_url="https://cdn.disney.com/ads/espn1.mp4", format="video", target_audience={"age_range":"25-55","location":"USA","device":"Smart TV"}, budget=15000)

        slot1 = AdSlot.objects.create(channel="Disney+", start_time="2025-09-15 18:00:00", end_time="2025-09-15 18:30:00", price=100, status="Available")
        slot2 = AdSlot.objects.create(channel="Hulu", start_time="2025-09-15 19:00:00", end_time="2025-09-15 19:30:00", price=120, status="Booked")
        slot3 = AdSlot.objects.create(channel="ESPN", start_time="2025-09-15 20:00:00", end_time="2025-09-15 20:30:00", price=150, status="Available")
        slot4 = AdSlot.objects.create(channel="Disney+", start_time="2025-09-16 21:00:00", end_time="2025-09-16 21:30:00", price=130, status="Available")

        Booking.objects.create(ad=ad1, ad_slot=slot2, status="Confirmed")
        Booking.objects.create(ad=ad3, ad_slot=slot3, status="Pending")

        Metrics.objects.create(ad=ad1, impressions=15000, clicks=350, timestamp="2025-09-15 19:00:00")
        Metrics.objects.create(ad=ad1, impressions=17000, clicks=400, timestamp="2025-09-16 19:00:00")
        Metrics.objects.create(ad=ad2, impressions=25000, clicks=500, timestamp="2025-09-15 20:00:00")
        Metrics.objects.create(ad=ad3, impressions=12000, clicks=280, timestamp="2025-09-15 21:00:00")

        self.stdout.write(self.style.SUCCESS("Seeded sample data."))
