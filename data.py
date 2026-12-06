import json
import config



def load_appointments():
    try:
        with open(config.APPOINTMENTS_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_appointments(appointments):
    with open(config.APPOINTMENTS_FILE, "w") as file:
        json.dump(appointments, file, indent=2)
