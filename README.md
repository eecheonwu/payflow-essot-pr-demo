# PayFlow Ledger Service (ESSOT Demo Repository)

Lightweight Python billing service used to demonstrate architecture-first SSOT governance,
Knowledge Graph traceability, architectural drift detection, and bounded Forge repair.

## Architecture Rule (ADR-003)
- Application services in `app/services/` must depend exclusively on the `PaymentGateway`
  abstraction in `app/ports/payment_gateway.py`.
- Direct HTTP client (`httpx`) or vendor SDK calls inside `app/services/billing.py`
  violate `ADR-003` and break testability and gateway isolation.
