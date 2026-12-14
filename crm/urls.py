from django.urls import path
from . import views

urlpatterns=[
    path("",views.dashboard,name="dashboard"),
    path("scanner/",views.business_scanner,name="business_scanner"),
    path("leads/",views.leads,name="leads"),
    path("leads/add/",views.add_lead,name="add_lead"),
    path("leads/<int:pk>/",views.lead_detail,name="lead_detail"),
    path("leads/<int:pk>/stage/",views.update_stage,name="update_stage"),
    path("projects/add/<int:lead_id>/",views.add_project,name="add_project"),
    path("projects/<int:pk>/",views.project_detail,name="project_detail"),
    path("projects/<int:pk>/brief/",views.figma_brief,name="figma_brief"),
    path("outreach/<int:lead_id>/",views.create_outreach,name="create_outreach"),
]
