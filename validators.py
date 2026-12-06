from datetime import datetime


def is_valid_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_valid_time(text):
    try:
        datetime.strptime(text, "%H:%M")
        return True
    except ValueError:
        return False


def validate_booking(form):
    errors = []

    name = form.get("name", "").strip()
    email = form.get("email", "").strip()

    if len(name) < 2 or len(name) > 60:
        errors.append("Please enter your name (2 to 60 characters).")

    if "@" not in email or "." not in email.split("@")[-1] or " " in email:
        errors.append("Please enter a valid email address.")

    if not form.get("service_id", "").isdigit():
        errors.append("Please choose a service.")

    if not is_valid_date(form.get("date", "")):
        errors.append("Please choose a valid date.")

    if not is_valid_time(form.get("start_time", "")):
        errors.append("Please choose a time.")

    return errors


def validate_slot_request(day, service_id):
    if not is_valid_date(day):
        return "Please choose a valid date."
    if not service_id.isdigit():
        return "Please choose a service."
    return None
