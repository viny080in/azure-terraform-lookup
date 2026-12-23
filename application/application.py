
import os
import logging
import requests

from flask import Flask, render_template, jsonify, request
from azure.identity import DefaultAzureCredential

app = Flask(__name__, template_folder=".")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

credential = DefaultAzureCredential()

def get_azure_token():
    return credential.get_token(
        "https://management.azure.com/.default"
    ).token


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Azure Terraform Lookup"
    })


@app.route("/api/status")
def status():
    return jsonify({
        "resource_group": os.getenv("AZURE_RESOURCE_GROUP"),
        "automation_account": os.getenv("AZURE_AUTOMATION_ACCOUNT"),
        "runbook": os.getenv("AZURE_AUTOMATION_RUNBOOK")
    })


@app.route("/api/terraform/inventory", methods=["POST"])
def terraform_inventory():
    try:
            api_key = request.headers.get("X-API-Key", "")
    expected_key = os.getenv("INVENTORY_API_KEY", "")

    if not expected_key or not __import__("hmac").compare_digest(
        api_key, expected_key
    ):
        return jsonify({"status": "unauthorized"}), 401
        
        subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]
        resource_group = os.environ["AZURE_RESOURCE_GROUP"]
        account = os.environ["AZURE_AUTOMATION_ACCOUNT"]
        runbook = os.environ["AZURE_AUTOMATION_RUNBOOK"]

        token = get_azure_token()

        url = (
            f"https://management.azure.com/subscriptions/"
            f"{subscription_id}/resourceGroups/{resource_group}/"
            f"providers/Microsoft.Automation/automationAccounts/"
            f"{account}/jobs"
            f"?api-version=2023-11-01"
        )

        job_id = __import__("uuid").uuid4()

        payload = {
            "properties": {
                "runbook": {"name": runbook},
                "parameters": {},
                "runOn": ""
            }
        }

        response = requests.put(
            f"{url}/{job_id}",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        return jsonify({
            "status": "submitted",
            "job_id": str(job_id),
            "message": "Azure Automation job submitted"
        }), 202

    except Exception:
        logger.exception("Automation job submission failed")
        return jsonify({
            "status": "error",
            "message": "Automation job submission failed. Check application logs."
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000))
    )
