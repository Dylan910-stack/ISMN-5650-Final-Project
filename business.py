from datetime import date, datetime
import config
import data
import ai

def get_service(service_id):
    for service in config.SERVICES:
        if service["id"] == service_id:
            return service
    return None


def to_minutes(time_text):
    hours, minutes = time_text.split(":")
    return int(hours) * 60 + int(minutes)


def to_time_text(total_minutes):
    return f"{total_minutes // 60:02d}:{total_minutes % 60:02d}"


def to_12_hour(time_text):
    total = to_minutes(time_text)
    hours = total // 60
    minutes = total % 60
    suffix = "AM" if hours < 12 else "PM"
    hours = hours % 12
    if hours == 0:
        hours = 12
    return f"{hours}:{minutes:02d} {suffix}"


def add_labels(appointment):
    day = datetime.strptime(appointment["date"], "%Y-%m-%d")
    appointment["date_label"] = day.strftime("%A, %B %d, %Y")
    appointment["start_label"] = to_12_hour(appointment["start_time"])
    appointment["end_label"] = to_12_hour(appointment["end_time"])


def get_available_slots(day_text, service_id):
    service = get_service(service_id)
    if service is None:
        return []

    day = datetime.strptime(day_text, "%Y-%m-%d").date()
    if day < date.today() or day.weekday() in config.CLOSED_DAYS:
        return []

    appointments = data.load_appointments()
    slots = []
    start = config.OPEN_HOUR * 60
    closing = config.CLOSE_HOUR * 60

    while start + service["minutes"] <= closing:
        end = start + service["minutes"]
        free = True

        for appointment in appointments:
            if appointment["date"] == day_text and appointment["status"] == "booked":
                if start < to_minutes(appointment["end_time"]) and end > to_minutes(appointment["start_time"]):
                    free = False

        if day == date.today():
            now = datetime.now()
            if start <= now.hour * 60 + now.minute:
                free = False

        if free:
            slots.append(to_time_text(start))
        start += config.SLOT_MINUTES

    return slots

def book_appointment(name, email, service_id, day_text, start_time):
    service = get_service(service_id)

    if service is None or start_time not in get_available_slots(day_text, service_id):
        return None, "Sorry, that time is not available. Please pick another time."

    appointments = data.load_appointments()
    appointment = {
        "id": len(appointments) + 1,
        "name": name,
        "email": email,
        "service_name": service["name"],
        "price": service["price"],
        "date": day_text,
        "start_time": start_time,
        "end_time": to_time_text(to_minutes(start_time) + service["minutes"]),
        "status": "booked",
    }
    appointments.append(appointment)
    data.save_appointments(appointments)
    return appointment, None

def start_time_of(appointment):
    return appointment["start_time"]

def daily_schedule(day_text):
    todays = []
    booked_count = 0
    revenue = 0

    for appointment in data.load_appointments():
        if appointment["date"] == day_text:
            add_labels(appointment)
            todays.append(appointment)
            if appointment["status"] == "booked":
                booked_count += 1
                revenue += appointment["price"]

    todays.sort(key=start_time_of)
    return {"appointments": todays, "booked_count": booked_count, "revenue": revenue}

def cancel_appointment(appointment_id):
    appointments = data.load_appointments()
    for appointment in appointments:
        if appointment["id"] == appointment_id:
            appointment["status"] = "cancelled"
            data.save_appointments(appointments)
            return appointment
    return None

def make_reminder(appointment_id):
    for appointment in data.load_appointments():
        if appointment["id"] == appointment_id:
            add_labels(appointment)
            first_name = appointment["name"].split()[0]

            message = ai.write_reminder(first_name, appointment["service_name"],
                                        appointment["date_label"], appointment["start_label"])
            if message is not None:
                return {"message": message, "ai_used": True}
            backup = (
                f"Hi {first_name}, this is a reminder of your {appointment['service_name']} "
                f"appointment at {config.BUSINESS_NAME} on {appointment['date_label']} "
                f"at {appointment['start_label']}. Please reply if you need to reschedule."
            )
            return {"message": backup, "ai_used": False}
    return None