from django.contrib import admin
from .models import Advertiser, Campaign, Ad, AdSlot, Booking, Metrics
admin.site.register(Advertiser)
admin.site.register(Campaign)
admin.site.register(Ad)
admin.site.register(AdSlot)
admin.site.register(Booking)
admin.site.register(Metrics)
