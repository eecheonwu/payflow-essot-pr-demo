# ADR-003: PaymentGateway Adapter Boundary

## Status
Accepted

## Decision
- `BillingService` in `app/services/billing.py` MUST delegate all payment execution to `self.gateway.charge(customer_id, amount_cents, currency)` defined by `PaymentGateway` in `app/ports/payment_gateway.py`.
- New payment providers MUST be implemented as adapter classes under `app/adapters/` extending `PaymentGateway`.

## Prohibited Patterns
- Importing `httpx` or vendor HTTP SDKs directly inside `app/services/`.
- Bypassing `self.gateway.charge(...)` or returning hardcoded/direct bypass receipts from `BillingService.process_invoice_payment`.
