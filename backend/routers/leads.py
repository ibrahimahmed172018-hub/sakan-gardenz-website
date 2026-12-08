"""Interest/lead registrations from the website form.

Right now a lead is only validated and written to the logs (visible in
Vercel → Project → Logs). When a database or CRM is added, save it inside
`create_lead` — the endpoint contract stays the same.
"""

import json
import logging
from datetime import datetime, timezone
from urllib.parse import quote

from fastapi import APIRouter, status

from backend.config import settings
from backend.schemas import LeadIn, LeadOut

log = logging.getLogger("sakan.leads")
router = APIRouter(prefix="/leads", tags=["leads"])


def _whatsapp_text(lead: LeadIn) -> str:
    if lead.lang == "en":
        lines = ["Interest request – Sakan Gardenz", f"Name: {lead.name}", f"Mobile: {lead.phone}"]
        labels = ("Apartment", "Payment", "Time")
    else:
        lines = ["طلب اهتمام – Sakan Gardenz", f"الاسم: {lead.name}", f"الموبايل: {lead.phone}"]
        labels = ("الشقة", "الدفع", "الوقت")
    for label, value in zip(labels, (lead.unit, lead.payment, lead.contact_time)):
        if value:
            lines.append(f"{label}: {value}")
    return "\n".join(lines)


@router.post("", response_model=LeadOut, status_code=status.HTTP_201_CREATED)
def create_lead(lead: LeadIn) -> LeadOut:
    """Validate a lead and return a ready WhatsApp link for the sales team."""
    received = datetime.now(timezone.utc)
    # TODO: save to a database / send to CRM or email here.
    log.info("lead %s", json.dumps({**lead.model_dump(), "received_at": received.isoformat()}, ensure_ascii=False))
    url = f"https://wa.me/{settings.sales_whatsapp}?text={quote(_whatsapp_text(lead))}"
    return LeadOut(received_at=received, whatsapp_url=url)
