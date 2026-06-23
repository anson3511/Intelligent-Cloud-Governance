from azure.identity import DefaultAzureCredential
from azure.mgmt.resource import ResourceManagementClient
import os


def check_tags():

    missing_tag_count = 0

    subscription_id = os.environ["AZURE_SUBSCRIPTION_ID"]

    credential = DefaultAzureCredential()

    resource_client = ResourceManagementClient(
        credential,
        subscription_id
    )

    print("\nChecking tags:\n")

    required_tags = [
        "Owner",
        "Environment",
        "CostCenter"
    ]

    for resource in resource_client.resources.list():

        tags = resource.tags or {}

        print(f"Resource: {resource.name}")
        print(f"Current tags: {tags}")

        missing_tags = []

        for tag in required_tags:
            if tag not in tags:
                missing_tags.append(tag)

        if missing_tags:

            missing_tag_count += 1

            print(f"Missing tags: {missing_tags}")
            print("--------------------------")

    return missing_tag_count