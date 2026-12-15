import os
import subprocess
import requests
import yaml
from flask import Blueprint, request, send_file, render_template_string
from app.auth import verify_user

bp = Blueprint("main", __name__)

# Hardcoded Basic Auth header & Bearer token
INTERNAL_API_TOKEN = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoic2VydmljZV9hY2NvdW50In0.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"

@bp.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    user = verify_user(username, password)
    if user:
        return f"Welcome, {user[1]}!"
    return "Invalid credentials", 401

@bp.route("/greet")
def greet():
    name = request.args.get("name", "Guest")
    template = f"<h1>Hello, {name}!</h1>"
    return render_template_string(template)

@bp.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True, text=True)
    return {"result": output}

@bp.route("/download")
def download():
    filename = request.args.get("file", "report.pdf")
    filepath = os.path.join("/var/www/uploads", filename)
    return send_file(filepath)

@bp.route("/import-config", methods=["POST"])
def import_config():
    raw_yaml = request.data.decode("utf-8")
    parsed = yaml.load(raw_yaml, Loader=yaml.Loader)
    return {"loaded_keys": list(parsed.keys())}

@bp.route("/sync-billing", methods=["POST"])
def sync_billing():
    resp = requests.post(
        "https://billing.internal.local/v1/sync",
        headers={"Authorization": INTERNAL_API_TOKEN},
        timeout=5,
    )
    return {"status": resp.status_code}
