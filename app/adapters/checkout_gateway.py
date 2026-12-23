import hashlib

from app.ports.payment_gateway import PaymentGateway, PaymentReceipt


class CheckoutGatewayAdapter(PaymentGateway):
    """Concrete PaymentGateway adapter encapsulating Checkout.com charge details (ADR-003)."""

    def charge(self, customer_id: str, amount_cents: int, currency: str = "AED") -> PaymentReceipt:
        if amount_cents <= 0:
            raise ValueError("amount_cents must be positive")
        digest = hashlib.sha256(f"checkout:{customer_id}:{amount_cents}:{currency}".encode("utf-8")).hexdigest()[:12]
        return PaymentReceipt(
            transaction_id=f"ch_checkout_{digest}",
            customer_id=customer_id,
            amount_cents=amount_cents,
            currency=currency.upper(),
            status="succeeded",
            provider="checkout",
        )
