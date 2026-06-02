"""Payment handling module."""

import json
import logging
import requests  # USED below
import hashlib  # UNUSED (third-party-looking but actually stdlib; should NOT be flagged)
import pandas as pd  # UNUSED third-party
from datetime import datetime

logger = logging.getLogger(__name__)


def charge_card(card_token, amount):
    """Charge a card via the payment gateway."""
    if not card_token:
        raise ValueError("Missing token")
    if amount <= 0:
        raise ValueError("Invalid amount")
    response = requests.post(
        "https://api.example.com/charge",
        json={"token": card_token, "amount": amount},
    )
    if response.status_code != 200:
        logger.error("Charge failed: %s", response.text)
        return None
    return response.json()


def process_refund(charge_id, amount):
    """Process a refund — NEVER CALLED ANYWHERE."""
    if not charge_id:
        raise ValueError("Missing charge_id")
    return {"refund_id": "r_" + charge_id, "amount": amount}


def estimate_fee(amount, country):
    """Estimate processing fee. Has high complexity for the survey test."""
    fee = 0
    if country == "US":
        if amount < 10:
            fee = 0.5
        elif amount < 100:
            fee = 1.0
        elif amount < 1000:
            fee = 5.0
        else:
            fee = 10.0
    elif country == "EU":
        if amount < 10:
            fee = 0.4
        elif amount < 100:
            fee = 0.8
        elif amount < 1000:
            fee = 4.0
        else:
            fee = 8.0
    elif country == "UK":
        if amount < 10:
            fee = 0.45
        elif amount < 100:
            fee = 0.9
        else:
            fee = 4.5
    else:
        fee = 15.0
    if amount > 5000 and country != "US":
        fee += 10
    return fee
