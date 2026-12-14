# WebGrow Pro — Django starter

A Windows-friendly CRM starter for a small website agency. It includes lead capture, lead scoring, pipeline stages, outreach drafts, project briefs, Figma handoff and admin-controlled ZAR quotations.

## Run on Windows 11
1. Install Python 3.11+.
2. Extract this folder and open it in VS Code.
3. In PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```
4. Open http://127.0.0.1:8000 and sign in with your superuser account.

## Included
- Dashboard and lead CRM.
- Manual lead capture with social links, Google Maps URL, follower/review counts and website field.
- Transparent opportunity score (not a guarantee of buying intent).
- Personalised email/WhatsApp message drafts; drafts are not sent automatically.
- Lead stages from New to Sale Won.
- Website project creation, Figma brief export, design/preview URL fields.
- Admin quote, deposit, agreed amount and domain recurring cost fields.

## Important integrations still to connect
- **Business discovery:** connect Google Places API (Text Search/Places Details) with an API key and billing. For Facebook, Instagram and TikTok use official APIs, approved partner tools, or manually supplied public profile URLs/exports. Do not scrape pages or bypass platform controls. Follower counts may not be available through official APIs for arbitrary accounts.
- **Website verification:** check the business's official website field and verify candidates manually; a blank listing URL does not prove the business has no website.
- **Outreach:** connect an email provider and WhatsApp Business Platform only after configuration. Keep human approval, opt-out/suppression handling and contact-source records. Follow POPIA, platform terms and applicable direct-marketing rules.
- **Figma:** this starter exports a structured design brief and stores a Figma URL. To create editable Figma designs automatically, build/install a Figma plugin that reads a generated design specification and creates frames/components using the Figma Plugin API. The Figma REST API is not a general-purpose endpoint for creating arbitrary editable designs.
- **AI design generation:** connect an LLM to generate the design specification and website copy, then pass it to your Figma plugin. Review all output before client presentation.

## Keep it online 24/7
For production, deploy to a managed host or VPS with HTTPS, PostgreSQL, Gunicorn, environment variables, backups, monitoring and a process manager. Configure a scheduled worker (Celery + Redis or platform cron) for discovery jobs. This local starter does not run continuously when your Windows PC is off, and does not yet contain live social-network/API integrations.

## Pricing suggestion
Use the admin quote fields to set a once-off build fee and separately record domain/hosting/maintenance recurring costs. Quote after scope review; do not promise a fixed price based only on follower count.
