import ast
from pathlib import Path
import pytest

from app.ports.payment_gateway import PaymentGateway, PaymentReceipt
from app.services.billing import BillingService


class StubPaymentGateway(PaymentGateway):
    """In-memory test double verifying ADR-003 port delegation."""

    def __init__(self):
        self.calls = []

    def charge(self, customer_id: str, amount_cents: int, currency: str = "AED") -> PaymentReceipt:
        self.calls.append((customer_id, amount_cents, currency))
        return PaymentReceipt(
            transaction_id="ch_stub_001",
            customer_id=customer_id,
            amount_cents=amount_cents,
            currency=currency.upper(),
            status="succeeded",
            provider="stub",
        )


def test_calculate_invoice_total_cents_includes_uae_vat():
    svc = BillingService(gateway=StubPaymentGateway())
    assert svc.calculate_invoice_total_cents(10000, vat_rate=0.05) == 10500


def test_calculate_invoice_total_rejects_non_positive_subtotal():
    svc = BillingService(gateway=StubPaymentGateway())
    with pytest.raises(ValueError):
        svc.calculate_invoice_total_cents(0)


def test_billing_service_delegates_to_payment_gateway_port():
    """Enforces ADR-003: BillingService must delegate charges to PaymentGateway.charge()."""
    stub = StubPaymentGateway()
    svc = BillingService(gateway=stub)

    receipt = svc.process_invoice_payment(customer_id="cust_difc_01", subtotal_cents=10000, currency="AED")

    assert len(stub.calls) == 1
    assert stub.calls[0] == ("cust_difc_01", 10500, "AED")
    assert receipt.transaction_id == "ch_stub_001"
    assert receipt.provider == "stub"


def test_billing_service_does_not_import_httpx_directly():
    """Enforces ADR-003: app/services/billing.py must not import httpx directly."""
    billing_path = Path(__file__).resolve().parents[1] / "app" / "services" / "billing.py"
    tree = ast.parse(billing_path.read_text(encoding="utf-8"))
    imported_modules = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported_modules.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported_modules.add(node.module.split(".")[0])

    assert "httpx" not in imported_modules, "ADR-003 violation: direct httpx import inside BillingService"
