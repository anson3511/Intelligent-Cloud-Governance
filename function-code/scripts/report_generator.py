from scripts.send_email_notification import send_email_notification


def generate_report(
    running_vm_count,
    missing_tag_count,
    public_ip_count
):

    risk_level = "Low"

    if public_ip_count > 0:
        risk_level = "Medium"

    print()
    print("====================================")
    print(" Cloud Governance Report")
    print("====================================")

    print(f"Running VMs           : {running_vm_count}")
    print(f"Resources Missing Tags: {missing_tag_count}")
    print(f"Public IPs Found      : {public_ip_count}")
    print(f"Security Risk Level   : {risk_level}")

    print("====================================")

    send_email_notification(
        "Cloud Governance Report",
        f"""
Running VMs: {running_vm_count}

Resources Missing Tags: {missing_tag_count}

Public IPs Found: {public_ip_count}

Security Risk Level: {risk_level}
"""
    )