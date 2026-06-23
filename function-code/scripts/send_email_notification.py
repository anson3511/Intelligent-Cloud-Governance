import requests
import logging

LOGIC_APP_URL = "https://prod-13.canadacentral.logic.azure.com:443/workflows/699ee3759601487686846560769d4914/triggers/When_an_HTTP_request_is_received/paths/invoke?api-version=2016-10-01&sp=%2Ftriggers%2FWhen_an_HTTP_request_is_received%2Frun&sv=1.0&sig=Xx78uPNXUpSQRpv44SR75kBBo3tFdDNio6AxNGiv_Jo"


def send_email_notification(subject, message):

    body = {
        "subject": subject,
        "message": message
    }

    try:

        response = requests.post(
            LOGIC_APP_URL,
            json=body
        )

        logging.info(
            f"Email notification sent. Status code: {response.status_code}"
        )

    except Exception as e:

        logging.error(
            f"Failed to send email: {e}"
        )


send_email_notification(
    "Cloud Governance Test",
    "Hello from Python and Azure Functions!"
)