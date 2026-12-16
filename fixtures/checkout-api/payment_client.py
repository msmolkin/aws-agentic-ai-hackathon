"""Payment gateway client for checkout-api."""

from __future__ import annotations

import os

GATEWAY_URL = os.environ.get("PAYMENT_GATEWAY_URL", "https://gateway.example/charge")



import time
import requests

MAX_RETRIES = 3
BACKOFF_BASE_MS = 200


def charge_gateway(payload: dict) -> dict:
    """Call the payment gateway with retries."""
    for attempt in range(MAX_RETRIES):
        try:
            return requests.post(GATEWAY_URL, json=payload, timeout=5).json()
        except requests.RequestException:
            if attempt < MAX_RETRIES - 1:
                time.sleep((BACKOFF_BASE_MS / 1000) * (2 ** attempt))
    raise RuntimeError("payment gateway unavailable")
