import logging

from scripts.check_vm_schedule import check_vm_schedule
from scripts.check_vm_environment import check_vm_environment
from scripts.stop_vm import stop_vm
from scripts.start_vm import start_vm
from scripts.send_email_notification import send_email_notification


def auto_remediation():

    logging.info("Starting Auto Remediation")
    logging.info("-------------------------")

    dev_vms = check_vm_environment()

    if check_vm_schedule():

        logging.info("Business hours are active.")

        if len(dev_vms) == 0:
            logging.info("No Dev VMs found.")
            return

        for vm in dev_vms:

            vm_name = vm["name"]
            resource_group = vm["resource_group"]

            logging.info(f"Starting Dev VM: {vm_name}")

            start_vm(
                vm_name,
                resource_group
            )

            send_email_notification(
                "Cloud Governance Alert",
                f"Dev VM {vm_name} was started automatically."
            )

    else:

        logging.info("Outside business hours.")

        if len(dev_vms) == 0:
            logging.info("No Dev VMs found.")
            return

        for vm in dev_vms:

            vm_name = vm["name"]
            resource_group = vm["resource_group"]

            logging.info(f"Stopping Dev VM: {vm_name}")

            stop_vm(
                resource_group,
                vm_name
            )

            send_email_notification(
                "Cloud Governance Alert",
                f"Dev VM {vm_name} was stopped automatically."
            )