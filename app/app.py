import json
import logging
import os
import sys
from datetime import datetime, timezone

from flask import Flask, request, render_template, redirect
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Security logs go to stdout as one JSON line per event.
logger = logging.getLogger("sentinelship")
handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(logging.Formatter("%(message)s"))
logger.addHandler(handler)
logger.setLevel(logging.INFO)

# The password comes from an environment variable and is stored only as a salted hash.
USERS = {
    "admin": generate_password_hash(os.environ.get("ADMIN_PASSWORD", "change-me")),
}


def log_event(event, username, success):
    record = {
        "time": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "user": username,
        "src_ip": request.remote_addr,
        "user_agent": request.headers.get("User-Agent", ""),
        "success": success,
        "app": "sentinelship",
    }
    logger.info(json.dumps(record))


@app.route("/")
def home():
    return redirect("/login")


@app.route("/health")
def health():
    return {"status": "ok"}


@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    status = 200
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        stored_hash = USERS.get(username)
        if stored_hash and check_password_hash(stored_hash, password):
            message = f"Welcome, {username}!"
            log_event("login_success", username, True)
        else:
            message = "Invalid username or password"
            status = 401
            log_event("login_failed", username, False)
    return render_template("login.html", message=message), status


if __name__ == "__main__":
    app.run(host=os.environ.get("FLASK_HOST",
            "127.0.0.1"), port=5000)