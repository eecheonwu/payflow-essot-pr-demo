# PayFlow Ledger Service — ESSOT GitHub-Only PR Governance Demo

This repository demonstrates **ESSOT Architecture Guard** running purely via **GitHub Actions + ESSOT Cloud (`https://essot.space`)**, with **no local IDE or MCP editor connection required**.

## Governed Architecture Rule (`ADR-003`)
See [`ssot/adr-003-payment-gateway.md`](ssot/adr-003-payment-gateway.md):
- `app/services/billing.py` must delegate all charges through `self.gateway.charge(...)` (`app/ports/payment_gateway.py`).
- New payment providers must live in `app/adapters/` and extend `PaymentGateway`.
- Direct `httpx` or vendor SDK calls inside `app/services/` violate `ADR-003`.

## Pull Request Results
Open the **Pull requests** tab to inspect both live results (required status check + sticky PR governance comment + Actions Job Summary):
- **Blocked PR (`feat/direct-httpx-billing-bypass`):** Introduces a direct `httpx.Client` bypass in `app/services/billing.py` → `ESSOT / Architecture Guard` fails and blocks merge.
- **Passing PR (`feat/add-checkout-gateway-adapter`):** Adds a compliant `PaymentGateway` adapter in `app/adapters/` → `ESSOT / Architecture Guard` passes and allows merge.
