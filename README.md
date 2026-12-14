# WebGrow Pro — Django starter

A Windows-friendly CRM for a small website agency: lead capture, lead scoring, pipeline stages, outreach drafts, website projects, Figma briefs and ZAR quotations.

## Run on Windows 11
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```
Open http://127.0.0.1:8000 and sign in.

## Google Places business scanner setup
1. Open https://console.cloud.google.com/ and select/create a Google Cloud project.
2. Enable **Places API (New)** and configure billing.
3. Create an API key. Restrict it to Places API (New); keep it private and never put it in HTML or JavaScript.
4. In PowerShell, set the key for the current terminal session:
   ```powershell
   $env:GOOGLE_MAPS_API_KEY="YOUR_REAL_API_KEY"
   ```
   To persist it for future terminals, use Windows Environment Variables or `setx GOOGLE_MAPS_API_KEY "YOUR_REAL_API_KEY"` (open a new terminal afterwards).
5. Run the server and open **Business scanner** in the left navigation.
6. Search a category and location, for example `shisanyamas` in `Mayville, Durban, South Africa`.

The scanner calls the Places API Text Search endpoint from the Django server, requests only the fields it needs, and displays up to 20 live matches where Google did not return a `websiteUri`. It does not scrape Google Maps web pages, send messages, or automatically create CRM leads. Independently verify the business and contact details before manually adding a qualified lead.

## Google Maps and privacy compliance
- A missing `websiteUri` means only that the Google Business Profile did not return a website; it does not prove the business has no website.
- Google Places content has display, attribution, caching and storage restrictions. This implementation deliberately does not save Google business names, addresses, phone numbers, ratings or other Places content in the CRM. Display results with Google Maps attribution and review the current Google Maps Platform terms before expanding the feature.
- Do not scrape Google Maps pages or bypass API limits. API calls may incur charges; configure quotas and budget alerts in Google Cloud.
- Before contacting a business, independently verify its details and lawful basis/permission for the proposed direct marketing. Respect POPIA, applicable direct-marketing rules, opt-outs and platform terms. The scanner does not send email or WhatsApp messages.

## Existing CRM features
- Manual lead capture and transparent opportunity score.
- Lead stages from New to Sale Won.
- Personalised email/WhatsApp drafts (human-reviewed; not automatically sent).
- Website project creation, Figma brief export, design/preview URL fields.
- Admin quote, deposit, agreed amount and recurring domain cost fields.

## Running scans automatically
The scanner is currently user-triggered from the dashboard so you control Google API usage. To run recurring searches, deploy the project to an always-on host and configure a scheduled job/worker there. A Windows Task Scheduler job can also run a Django management command once one is configured for your chosen search categories and retention policy. The local development server is not a 24/7 production service; your PC must be on for local scheduled tasks.

## Production checklist
Use PostgreSQL, HTTPS, a production WSGI server, a secret environment variable, restricted API keys, backups, logging, monitoring, and a scheduled worker. Do not deploy with DEBUG=True or the development server.
