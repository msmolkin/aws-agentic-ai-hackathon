# Payment retry review rules (sample data)

Created: 2026-12-03 (post-INC-2041 / SUP-877 review)
Owner: platform team

- Retries in payment paths are capped at 3 attempts.
- Payment retries must use exponential backoff with a 200 ms base.
- Payment paths must include a circuit breaker for gateway failures.
- Every payment request must carry an idempotency key so retried checkouts cannot charge twice.
- Changes that violate these rules must be BLOCKed and linked to INC-2041.
