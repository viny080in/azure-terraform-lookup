import os
import logging
import uuid
import hmac

import requests
from flask import Flask, request, jsonify
from azure.identity import ManagedIdentityCredential

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_azure_token():
    credential = ManagedIdentityCredential()
    token = credential.get_token(
        "https://management.azure.com/.default"
    )
    return token.token


@app.route("/")
def home():
    return jsonify({
        "status": "running",
        "service": "Terraform Inventory API"
    }), 200


@app.route("/api/terraform/inventory", methods=["POST"])
def terraform_inventory():

    api_key = request.headers.get("X-API-Key", "")
    expected_key = os.getenv("INVENTORY_API_KEY", "")

    if not expected_key or not hmac.compare_digest(
        api_key, expected_key
    ):
        return jsonify({"status": "unauthorized"}), 401

    try:
        subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]
        resource_group = os.environ["AZURE_RESOURCE_GROUP"]
        account = os.environ["AZURE_AUTOMATION_ACCOUNT"]
        runbook = os.environ["AZURE_AUTOMATION_RUNBOOK"]

        token = get_azure_token()
        job_id = uuid.uuid4()

        url = (
            f"https://management.azure.com/subscriptions/"
            f"{subscription_id}/resourceGroups/{resource_group}/"
            f"providers/Microsoft.Automation/automationAccounts/"
            f"{account}/jobs/{job_id}"
            f"?api-version=2023-11-01"
        )

        payload = {
            "properties": {
                "runbook": {"name": runbook},
                "parameters": {}
            }
        }

        response = requests.put(
            url,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        azure_job = response.json()

        return jsonify({
            "status": "submitted",
            "job_resource_id": str(job_id),
            "job_execution_id": azure_job.get("properties", {}).get("jobId"),
            "runbook": runbook
        }), 202

    except Exception:
        logger.exception("Automation job submission failed")
        return jsonify({
            "status": "error",
            "message": "Automation job submission failed"
        }), 500


if __name__ == "__main__":
    app.run()
