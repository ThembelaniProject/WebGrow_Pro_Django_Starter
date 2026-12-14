from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from django.http import HttpResponse
from .models import Lead,Project,Outreach
from .forms import LeadForm,ProjectForm
from .google_places import search_local_businesses, PlacesAPIError

@login_required
def dashboard(request):
    qs=Lead.objects.all()
    return render(request,"dashboard.html",{"total":qs.count(),"qualified":qs.filter(score__gte=50).count(),"won":qs.filter(stage="won").count(),"pipeline":Project.objects.aggregate(v=Sum("quote_amount"))["v"] or 0,"leads":qs.order_by("-score","-created_at")[:8],"projects":Project.objects.order_by("-created_at")[:5]})

@login_required
def business_scanner(request):
    context={"scanned":False,"matches":[]}
    if request.method=="POST":
        category=request.POST.get("category","").strip()
        location=request.POST.get("location","").strip()
        context.update({"category":category,"location":location})
        if not category or not location:
            context["error"]="Enter both a business category and a location."
        else:
            try:
                places=search_local_businesses(f"{category} in {location}",page_size=20)
                context["scanned"]=True
                context["scanned_count"]=len(places)
                context["matches"]=[{
                    "name":(p.get("displayName") or {}).get("text","Business name unavailable"),
                    "address":p.get("formattedAddress",""),
                    "phone":p.get("nationalPhoneNumber",""),
                    "rating":p.get("rating"),
                    "maps_url":p.get("googleMapsUri",""),
                } for p in places if not p.get("websiteUri")]
            except PlacesAPIError as exc:
                context["error"]=str(exc)
    return render(request,"scanner.html",context)

@login_required
def leads(request):
    q=request.GET.get("q","")
    qs=Lead.objects.all().order_by("-score","-created_at")
    if q: qs=qs.filter(name__icontains=q)
    return render(request,"leads.html",{"leads":qs,"q":q})

@login_required
def add_lead(request):
    form=LeadForm(request.POST or None)
    if form.is_valid(): form.save(); messages.success(request,"Business lead saved."); return redirect("leads")
    return render(request,"form.html",{"form":form,"heading":"Add business lead"})

@login_required
def lead_detail(request,pk):
    lead=get_object_or_404(Lead,pk=pk)
    return render(request,"lead_detail.html",{"lead":lead})

@login_required
def update_stage(request,pk):
    lead=get_object_or_404(Lead,pk=pk)
    if request.method=="POST":
        stage=request.POST.get("stage")
        if stage in dict(Lead.STAGES): lead.stage=stage; lead.save()
    return redirect("lead_detail",pk=pk)

@login_required
def add_project(request,lead_id):
    lead=get_object_or_404(Lead,pk=lead_id)
    form=ProjectForm(request.POST or None)
    if form.is_valid():
        p=form.save(commit=False); p.lead=lead; p.save(); return redirect("project_detail",pk=p.pk)
    return render(request,"form.html",{"form":form,"heading":"Create website project","lead":lead})

@login_required
def project_detail(request,pk):
    p=get_object_or_404(Project,pk=pk)
    if request.method=="POST":
        for field in ["quote_amount","deposit_amount","agreed_amount","domain_monthly_cost","design_url","preview_url","status"]:
            if field in request.POST: setattr(p,field,request.POST[field])
        p.save(); messages.success(request,"Project updated.")
    return render(request,"project_detail.html",{"p":p})

@login_required
def figma_brief(request,pk):
    p=get_object_or_404(Project,pk=pk); l=p.lead
    brief=f"""FIGMA WEBSITE DESIGN BRIEF\nBusiness: {l.name}\nIndustry: {l.business_type}\nLocation: {l.location}\nSocial links: {l.facebook} {l.instagram} {l.tiktok}\nWebsite goal: Generate enquiries and build trust.\nPages: {p.pages}\nFeatures:\n{p.features}\nVisual direction: Premium, responsive, modern, accessible.\nDeliverables: Desktop and mobile homepage, reusable components, style guide, contact/booking CTA.\nClient approval required before development."""
    response=HttpResponse(brief,content_type="text/plain")
    response["Content-Disposition"]=f'attachment; filename="figma-brief-{p.pk}.txt"'
    return response

@login_required
def create_outreach(request,lead_id):
    l=get_object_or_404(Lead,pk=lead_id)
    if request.method=="POST":
        channel=request.POST.get("channel","email")
        body=request.POST.get("message","")
        Outreach.objects.create(lead=l,channel=channel,message=body)
        messages.success(request,"Draft saved. Review and obtain permission before sending.")
        return redirect("lead_detail",pk=l.pk)
    body=f"Hi {l.name}, I came across your business and liked what you're building. I noticed I couldn't find an official website for your business. I create professional, mobile-friendly websites that help businesses showcase services and receive enquiries. Would you be open to seeing a no-obligation concept? Regards, WebGrow."
    return render(request,"outreach.html",{"lead":l,"body":body})
