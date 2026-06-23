from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
from scripts.send_email_notification import send_email_notification
import os


def stop_vm(resource_group, vm_name):

    subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

    credential = DefaultAzureCredential()

    compute_client = ComputeManagementClient(
        credential,
        subscription_id
    )

    print()
    print(f"Stopping VM: {vm_name}")

    operation = compute_client.virtual_machines.begin_power_off(
        resource_group,
        vm_name
    )

    operation.wait()

    print(f"{vm_name} stopped successfully.")

    send_email_notification(
        subject="Dev VM Stopped",
        message=f"The VM {vm_name} has been stopped automatically by Intelligent Cloud Governance."
    )