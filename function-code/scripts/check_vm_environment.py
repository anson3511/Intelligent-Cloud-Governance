from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
import os
import logging


def check_vm_environment():

    subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

    credential = DefaultAzureCredential()

    compute_client = ComputeManagementClient(
        credential,
        subscription_id
    )

    dev_vms = []

    logging.info("Listing VMs:")

    for vm in compute_client.virtual_machines.list_all():

        tags = vm.tags or {}

        logging.info(f"VM Name: {vm.name}")
        logging.info(f"Tags: {tags}")

        if tags.get("Environment") == "Dev":

            logging.info("Environment tag = Dev")

            resource_group = vm.id.split("/")[4]

            dev_vms.append(
                {
                    "name": vm.name,
                    "resource_group": resource_group
                }
            )

            logging.info(f"Dev VM found: {vm.name}")

    return dev_vms