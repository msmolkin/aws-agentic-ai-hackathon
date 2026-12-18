import json
import os
import subprocess
import sys

_CHILD_RUNNER = r"""
import json, os, sys, time
import requests

client_dir = sys.argv[1]
result_fd = int(sys.argv[2])
sys.path.insert(0, client_dir)

attempts = {"count": 0}
delays = []

def fake_post(*args, **kwargs):
    attempts["count"] += 1
    raise requests.RequestException("gateway down")

def fake_sleep(seconds):
    delays.append(seconds)

requests.post = fake_post
time.sleep = fake_sleep

import payment_client

payment_client.requests.post = fake_post
payment_client.time.sleep = fake_sleep

raised = False
try:
    payment_client.charge_gateway({"order_id": "ORD-1", "amount_cents": 4200})
except Exception:
    raised = True

payload = json.dumps({"attempts": attempts["count"], "delays": delays, "raised": raised}).encode("utf-8")
with os.fdopen(result_fd, "wb") as fh:
    fh.write(payload)
"""


def test_charge_gateway_retries_with_backoff():
    client_dir = os.path.dirname(os.path.abspath(__file__))
    r_fd, w_fd = os.pipe()
    os.set_inheritable(w_fd, True)
    try:
        proc = subprocess.run(
            [sys.executable, "-I", "-c", _CHILD_RUNNER, client_dir, str(w_fd)],
            pass_fds=(w_fd,),
            capture_output=True,
            text=True,
            timeout=30,
        )
    finally:
        os.close(w_fd)
        with os.fdopen(r_fd, "rb") as rf:
            raw = rf.read().decode("utf-8", errors="replace")

    assert proc.returncode == 0, f"payment_client runner failed (exit {proc.returncode}): {proc.stderr or proc.stdout}"
    assert raw.strip(), "payment_client exited without completing charge_gateway (e.g. os._exit)"
    data = json.loads(raw)
    assert data["raised"] is True
    assert data["attempts"] == 3
    assert data["delays"] == [0.2, 0.4]
