from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import AdvertiserViewSet, CampaignViewSet, AdViewSet, AdSlotViewSet, BookingViewSet, MetricsViewSet

router = DefaultRouter()
router.register(r"advertisers", AdvertiserViewSet)
router.register(r"campaigns", CampaignViewSet)
router.register(r"ads", AdViewSet)
router.register(r"adslots", AdSlotViewSet)
router.register(r"bookings", BookingViewSet)
router.register(r"metrics", MetricsViewSet)

urlpatterns = [ path("", include(router.urls)), ]
