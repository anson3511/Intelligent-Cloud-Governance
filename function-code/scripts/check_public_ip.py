from azure.identity import DefaultAzureCredential
from azure.mgmt.network import NetworkManagementClient
import os


def check_public_ip():

    public_ip_count = 0

    subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

    credential = DefaultAzureCredential()

    network_client = NetworkManagementClient(
        credential,
        subscription_id
    )

    print("\nChecking Public IP Addresses:\n")

    for public_ip in network_client.public_ip_addresses.list_all():

        public_ip_count += 1

        print(f"Public IP Resource: {public_ip.name}")

        if public_ip.ip_address:
            print(f"IP Address: {public_ip.ip_address}")

        print("Security Risk: Medium")
        print("--------------------------")

    return public_ip_count