from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.ports.payment_gateway import PaymentReceipt
from app.services.billing import BillingService

app = FastAPI(title="PayFlow Ledger Service", version="0.1.0")


class ChargeInvoiceRequest(BaseModel):
    customer_id: str
    subtotal_cents: int = Field(gt=0)
    currency: str = "AED"


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "service": "payflow-ledger"}


@app.post("/invoices/charge", response_model=PaymentReceipt)
def charge_invoice(payload: ChargeInvoiceRequest) -> PaymentReceipt:
    service = BillingService()
    return service.process_invoice_payment(
        customer_id=payload.customer_id,
        subtotal_cents=payload.subtotal_cents,
        currency=payload.currency,
    )
