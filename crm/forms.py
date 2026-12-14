from django import forms
from .models import Lead,Project
class LeadForm(forms.ModelForm):
 class Meta:
  model=Lead; fields=["name","business_type","location","phone","email","website","facebook","instagram","tiktok","google_maps","followers","reviews","rating","source","consent_status","notes"]
class ProjectForm(forms.ModelForm):
 class Meta:
  model=Project; fields=["project_name","pages","features","complexity","deadline"]
