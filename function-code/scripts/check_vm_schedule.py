from datetime import datetime


def check_vm_schedule():

    current_hour = datetime.now().hour

    if current_hour >= 19:
        return True

    return False