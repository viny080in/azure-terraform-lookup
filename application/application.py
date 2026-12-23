
import os
import logging
from flask import Flask, render_template, jsonify

app = Flask(__name__, template_folder=".")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Azure Terraform Lookup",
        "managed_identity": "configured",
        "automation_account": bool(
            os.getenv("AZURE_AUTOMATION_ACCOUNT")
        ),
        "subscription": bool(
            os.getenv("AZURE_SUBSCRIPTION_ID")
        )
    })


@app.route("/api/status")
def status():
    return jsonify({
        "resource_group": os.getenv("AZURE_RESOURCE_GROUP"),
        "automation_account": os.getenv("AZURE_AUTOMATION_ACCOUNT")
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
