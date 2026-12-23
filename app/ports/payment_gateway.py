from abc import ABC, abstractmethod
from pydantic import BaseModel, Field


class PaymentReceipt(BaseModel):
    """Normalized payment confirmation returned by any PaymentGateway adapter."""

    transaction_id: str
    customer_id: str
    amount_cents: int = Field(gt=0)
    currency: str = "AED"
    status: str = "succeeded"
    provider: str


class PaymentGateway(ABC):
    """Hexagonal port isolating billing logic from external payment providers (ADR-003)."""

    @abstractmethod
    def charge(self, customer_id: str, amount_cents: int, currency: str = "AED") -> PaymentReceipt:
        """Execute a payment charge through the configured provider adapter."""
        raise NotImplementedError
