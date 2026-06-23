import os
import logging
from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
from scripts.send_email_notification import send_email_notification


def start_vm(vm_name, resource_group):

    logging.info(f"Starting VM: {vm_name}")

    subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

    credential = DefaultAzureCredential()

    compute_client = ComputeManagementClient(
        credential,
        subscription_id
    )

    compute_client.virtual_machines.begin_start(
        resource_group,
        vm_name
    ).wait()

    logging.info(f"{vm_name} started successfully.")

    send_email_notification(
        subject="Dev VM Started",
        message=f"The VM {vm_name} has been started automatically by Intelligent Cloud Governance."
    )