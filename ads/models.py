from django.db import models

class Advertiser(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    billing_info = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name

class Campaign(models.Model):
    DRAFT = "Draft"
    ACTIVE = "Active"
    PAUSED = "Paused"
    COMPLETED = "Completed"
    STATUS_CHOICES = [
        (DRAFT, "Draft"),
        (ACTIVE, "Active"),
        (PAUSED, "Paused"),
        (COMPLETED, "Completed"),
    ]
    advertiser = models.ForeignKey(Advertiser, on_delete=models.CASCADE, related_name="campaigns")
    name = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=DRAFT)
    def __str__(self):
        return f"{self.name} ({self.advertiser.name})"

class Ad(models.Model):
    VIDEO = "video"
    IMAGE = "image"
    FORMAT_CHOICES = [(VIDEO, "video"), (IMAGE, "image")]
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name="ads")
    creative_url = models.URLField()
    format = models.CharField(max_length=10, choices=FORMAT_CHOICES)
    target_audience = models.JSONField(default=dict)
    budget = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    def __str__(self):
        return f"Ad {self.id} for {self.campaign.name}"

class AdSlot(models.Model):
    DISNEY_PLUS = "Disney+"
    HULU = "Hulu"
    ESPN = "ESPN"
    CHANNEL_CHOICES = [(DISNEY_PLUS, "Disney+"), (HULU, "Hulu"), (ESPN, "ESPN")]
    channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=12, choices=[("Available","Available"),("Booked","Booked")], default="Available")
    class Meta:
        indexes = [models.Index(fields=["channel", "start_time"])]
    def __str__(self):
        return f"{self.channel} {self.start_time} - {self.end_time}"

class Booking(models.Model):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    FAILED = "Failed"
    STATUS_CHOICES = [(PENDING,"Pending"), (CONFIRMED,"Confirmed"), (FAILED,"Failed")]
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name="bookings")
    ad_slot = models.ForeignKey(AdSlot, on_delete=models.PROTECT, related_name="bookings")
    booked_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=PENDING)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["ad", "ad_slot"], name="uniq_ad_slot_per_ad")]
    def __str__(self):
        return f"Booking #{self.id} ({self.status})"

class Metrics(models.Model):
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name="metrics")
    impressions = models.PositiveIntegerField(default=0)
    clicks = models.PositiveIntegerField(default=0)
    timestamp = models.DateTimeField()
    class Meta:
        indexes = [models.Index(fields=["ad", "timestamp"])]
    def __str__(self):
        return f"Metrics ad={self.ad_id} ts={self.timestamp}"
