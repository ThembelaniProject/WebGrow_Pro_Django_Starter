from django.contrib import admin
from .models import Lead, Project, Outreach
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
 list_display=("name","business_type","location","followers","score","stage","website")
 list_filter=("stage","business_type","source")
 search_fields=("name","location","email")
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
 list_display=("project_name","lead","status","quote_amount","agreed_amount")
@admin.register(Outreach)
class OutreachAdmin(admin.ModelAdmin):
 list_display=("lead","channel","status","created_at")
