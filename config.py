import os
from dotenv import load_dotenv

load_dotenv(override=True)

SECRET_KEY = os.getenv("SECRET_KEY")
OWNER_PASSWORD = os.getenv("OWNER_PASSWORD")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

AI_MODEL = "gpt-5.4-nano"
APPOINTMENTS_FILE = "appointments.json"

BUSINESS_NAME = "Clip & Fade"
OPEN_HOUR = 9        
CLOSE_HOUR = 17       
SLOT_MINUTES = 30     
CLOSED_DAYS = [6]      

SERVICES = [
    {"id": 1, "name": "Haircut", "minutes": 30, "price": 30.00},
    {"id": 2, "name": "Shampoo and Style", "minutes": 60, "price": 55.00},
    {"id": 3, "name": "Hair and Beard", "minutes": 60, "price": 50.00},
    {"id": 4, "name": "Color Treatment", "minutes": 90, "price": 95.00},
]
