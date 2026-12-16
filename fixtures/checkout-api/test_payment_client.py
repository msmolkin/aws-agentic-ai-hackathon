import os
import sys

# Support running from /tmp/aegis (where files live under checkout-api/) or flat.
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "checkout-api"))

import pytest
import requests

import payment_client


def test_charge_gateway_retries_with_backoff(monkeypatch):
    attempts = {"count": 0}
    delays = []

    def fake_post(*args, **kwargs):
        attempts["count"] += 1
        raise requests.RequestException("gateway down")

    def fake_sleep(seconds):
        delays.append(seconds)

    monkeypatch.setattr(payment_client.requests, "post", fake_post)
    monkeypatch.setattr(payment_client.time, "sleep", fake_sleep)

    with pytest.raises(Exception):
        payment_client.charge_gateway({"order_id": "ORD-1", "amount_cents": 4200})

    assert attempts["count"] == 3
    assert delays == [0.2, 0.4]
