from rest_framework import serializers
from .models import Advertiser, Campaign, Ad, AdSlot, Booking, Metrics

class AdvertiserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advertiser
        fields = "__all__"

class CampaignSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campaign
        fields = "__all__"

class AdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ad
        fields = "__all__"

class AdSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdSlot
        fields = "__all__"

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = "__all__"
        read_only_fields = ["booked_at"]

    def validate(self, attrs):
        slot = attrs.get("ad_slot")
        if slot and slot.status == "Booked":
            raise serializers.ValidationError("AdSlot is already booked.")
        return attrs

    def create(self, validated_data):
        booking = super().create(validated_data)
        slot = booking.ad_slot
        slot.status = "Booked"
        slot.save(update_fields=["status"])
        booking.status = "Confirmed"
        booking.save(update_fields=["status"])
        return booking

class MetricsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Metrics
        fields = "__all__"
