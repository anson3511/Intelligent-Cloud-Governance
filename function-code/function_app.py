import azure.functions as func
import logging

from scripts.check_vm_state import check_vm_state
from scripts.check_tags import check_tags
from scripts.check_public_ip import check_public_ip
from scripts.report_generator import generate_report
from scripts.auto_remediation import auto_remediation

app = func.FunctionApp()


@app.timer_trigger(
    schedule="0 */5 * * * *",
    arg_name="myTimer",
    run_on_startup=False,
    use_monitor=False
)
def ResourceScanner(myTimer: func.TimerRequest) -> None:

    if myTimer.past_due:
        logging.info("The timer is past due!")

    logging.info("Cloud Governance Scan Started")

    running_vm_count = check_vm_state()

    missing_tag_count = check_tags()

    public_ip_count = check_public_ip()

    generate_report(
        running_vm_count,
        missing_tag_count,
        public_ip_count
    )

    auto_remediation()

    logging.info("Cloud Governance Scan Finished")