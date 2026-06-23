from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient
import os


def check_vm_state():

    running_vm_count = 0

    subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

    credential = DefaultAzureCredential()

    compute_client = ComputeManagementClient(
        credential,
        subscription_id
    )

    print("\nListing VMs:\n")

    for vm in compute_client.virtual_machines.list_all():

        resource_group = vm.id.split("/")[4]

        vm_instance = compute_client.virtual_machines.instance_view(
            resource_group,
            vm.name
        )

        power_state = "Unknown"

        for status in vm_instance.statuses:
            if status.code.startswith("PowerState"):
                power_state = status.display_status

        if power_state == "VM running":
            running_vm_count += 1

        print(f"VM Name: {vm.name}")
        print(f"Location: {vm.location}")
        print(f"Power State: {power_state}")
        print("---------------------------")

    return running_vm_count