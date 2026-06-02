"""API endpoints."""

from flask import Flask, request, jsonify  # USED
import yaml  # UNUSED
from payments import charge_card

app = Flask(__name__)


@app.route("/charge", methods=["POST"])
def charge():
    data = request.get_json()
    if not data:
        return jsonify({"error": "no data"}), 400
    if "token" not in data:
        return jsonify({"error": "missing token"}), 400
    if "amount" not in data:
        return jsonify({"error": "missing amount"}), 400
    result = charge_card(data["token"], data["amount"])
    if result is None:
        return jsonify({"error": "charge failed"}), 500
    return jsonify(result)


def helper_never_called():
    """This is module-level, non-underscore, never called."""
    return "nope"


def _private_helper():
    """Private (underscore) — should NOT be flagged."""
    return "ok"
