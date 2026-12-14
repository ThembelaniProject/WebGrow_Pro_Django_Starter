from django.db import models
from django.contrib.auth.models import User

class Lead(models.Model):
    STAGES=[("new","New"),("qualified","Qualified"),("contacted","Contacted"),("interested","Interested"),("meeting","Meeting"),("won","Sale won"),("lost","Lost")]
    name=models.CharField(max_length=180)
    business_type=models.CharField(max_length=100,blank=True)
    location=models.CharField(max_length=160,blank=True)
    phone=models.CharField(max_length=50,blank=True)
    email=models.EmailField(blank=True)
    website=models.URLField(blank=True)
    facebook=models.URLField(blank=True); instagram=models.URLField(blank=True); tiktok=models.URLField(blank=True); google_maps=models.URLField(blank=True)
    followers=models.PositiveIntegerField(default=0)
    reviews=models.PositiveIntegerField(default=0)
    rating=models.DecimalField(max_digits=3,decimal_places=1,default=0)
    source=models.CharField(max_length=40,default="Manual")
    stage=models.CharField(max_length=20,choices=STAGES,default="new")
    score=models.PositiveIntegerField(default=0)
    notes=models.TextField(blank=True)
    consent_status=models.CharField(max_length=30,default="Not verified")
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def save(self,*args,**kwargs):
        self.score=min(100,(30 if not self.website else 0)+(min(self.followers//100,30))+(min(self.reviews,20))+(10 if self.email or self.phone else 0)+(10 if self.instagram or self.facebook or self.tiktok else 0))
        super().save(*args,**kwargs)
    def __str__(self): return self.name

class Project(models.Model):
    STATUSES=[("brief","Brief needed"),("design","Design in progress"),("review","Client review"),("approved","Design approved"),("development","Development"),("delivered","Delivered")]
    lead=models.ForeignKey(Lead,on_delete=models.CASCADE,related_name="projects")
    project_name=models.CharField(max_length=180)
    pages=models.PositiveIntegerField(default=5)
    features=models.TextField(blank=True,help_text="One feature per line")
    complexity=models.CharField(max_length=20,choices=[("basic","Basic"),("standard","Standard"),("advanced","Advanced")],default="standard")
    design_url=models.URLField(blank=True)
    preview_url=models.URLField(blank=True)
    status=models.CharField(max_length=20,choices=STATUSES,default="brief")
    quote_amount=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    deposit_amount=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    agreed_amount=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    domain_monthly_cost=models.DecimalField(max_digits=8,decimal_places=2,default=0)
    deadline=models.DateField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.project_name

class Outreach(models.Model):
    CHANNELS=[("email","Email"),("whatsapp","WhatsApp")]
    lead=models.ForeignKey(Lead,on_delete=models.CASCADE,related_name="outreach")
    channel=models.CharField(max_length=20,choices=CHANNELS)
    message=models.TextField()
    status=models.CharField(max_length=20,default="Draft",choices=[("Draft","Draft"),("Approved","Approved"),("Sent","Sent"),("Replied","Replied"),("Opted out","Opted out")])
    sent_at=models.DateTimeField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
