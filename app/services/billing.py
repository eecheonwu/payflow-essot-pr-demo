from typing import Optional

from app.ports.payment_gateway import PaymentGateway, PaymentReceipt
from app.adapters.stripe_gateway import StripeGatewayAdapter


class BillingService:
    """Invoice billing service governed by ADR-003 (PaymentGateway Adapter Boundary)."""

    def __init__(self, gateway: Optional[PaymentGateway] = None):
        self.gateway: PaymentGateway = gateway or StripeGatewayAdapter()

    def calculate_invoice_total_cents(self, subtotal_cents: int, vat_rate: float = 0.05) -> int:
        if subtotal_cents <= 0:
            raise ValueError("subtotal_cents must be greater than zero")
        if vat_rate < 0:
            raise ValueError("vat_rate cannot be negative")
        return round(subtotal_cents * (1.0 + vat_rate))

    def process_invoice_payment(
        self,
        customer_id: str,
        subtotal_cents: int,
        currency: str = "AED",
        vat_rate: float = 0.05,
    ) -> PaymentReceipt:
        total_cents = self.calculate_invoice_total_cents(subtotal_cents, vat_rate=vat_rate)
        return self.gateway.charge(
            customer_id=customer_id,
            amount_cents=total_cents,
            currency=currency,
        )
