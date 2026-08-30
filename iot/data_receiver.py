"""
IoT bridge script.

This module is meant to run on/near the physical vitals-monitoring hardware
(e.g. an ESP32 board, see iot/esp32_code/) and forward readings to a locally
running backend instance. It is NOT imported by the Streamlit dashboard or
any page in pages/, so it has no effect on the cloud/web deployment — the
dashboard works fully without this hardware bridge running.

Run it separately, only when you have the physical sensors/backend available:
    python iot/data_receiver.py
"""

import os
import requests

# Configurable so this can point at a local backend during hardware testing
# without editing code.
TRIAGE_ENDPOINT = os.environ.get("TRIAGE_INGEST_URL", "http://localhost:8000/triage")


def send_vitals(data, timeout=5):
    """Forward a vitals reading to the backend. Returns True on success.

    Never raises: if the backend or hardware bridge is unreachable (e.g. in
    a cloud environment with no local hardware), this logs the failure and
    returns False instead of crashing the caller.
    """
    try:
        response = requests.post(TRIAGE_ENDPOINT, json=data, timeout=timeout)
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"[iot] Could not reach backend at {TRIAGE_ENDPOINT}: {e}")
        return False


if __name__ == "__main__":
    print(
        "This script expects a local backend and connected hardware. "
        "It is not required for the Streamlit dashboard to run."
    )
