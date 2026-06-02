"""Flask app for T5A."""

from flask import Flask, jsonify
from data import USERS, POSTS

app = Flask(__name__)


@app.route("/users", methods=["GET"])
def list_users():
    return jsonify({"users": USERS})


@app.route("/posts", methods=["GET"])
def list_posts():
    return jsonify({"posts": POSTS})


if __name__ == "__main__":
    app.run(debug=True)
