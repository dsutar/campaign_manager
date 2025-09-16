from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db.models import Sum
from django.utils.dateparse import parse_datetime

from .models import Advertiser, Campaign, Ad, AdSlot, Booking, Metrics
from .serializers import (
    AdvertiserSerializer, CampaignSerializer, AdSerializer,
    AdSlotSerializer, BookingSerializer, MetricsSerializer
)

class AdvertiserViewSet(viewsets.ModelViewSet):
    queryset = Advertiser.objects.all().order_by("id")
    serializer_class = AdvertiserSerializer

class CampaignViewSet(viewsets.ModelViewSet):
    queryset = Campaign.objects.all().order_by("-start_date")
    serializer_class = CampaignSerializer

class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.all().order_by("id")
    serializer_class = AdSerializer

class AdSlotViewSet(viewsets.ModelViewSet):
    queryset = AdSlot.objects.all().order_by("start_time")
    serializer_class = AdSlotSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        status_param = self.request.query_params.get("status")
        channel = self.request.query_params.get("channel")
        if status_param:
            qs = qs.filter(status=status_param)
        if channel:
            qs = qs.filter(channel=channel)
        return qs

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.select_related("ad", "ad_slot").all().order_by("-booked_at")
    serializer_class = BookingSerializer

class MetricsViewSet(viewsets.ModelViewSet):
    queryset = Metrics.objects.select_related("ad").all().order_by("-timestamp")
    serializer_class = MetricsSerializer

    @action(detail=False, methods=["get"])
    def aggregate(self, request):
        # GET /api/metrics/aggregate/?campaign_id=&start=&end=
        campaign_id = request.query_params.get("campaign_id")
        start = request.query_params.get("start")
        end = request.query_params.get("end")
        qs = self.get_queryset()
        if campaign_id:
            qs = qs.filter(ad__campaign_id=campaign_id)
        if start:
            qs = qs.filter(timestamp__gte=parse_datetime(start))
        if end:
            qs = qs.filter(timestamp__lte=parse_datetime(end))
        data = qs.aggregate(impressions=Sum("impressions"), clicks=Sum("clicks"))
        return Response(data, status=status.HTTP_200_OK)
