# Clip & Fade Appointment Scheduler

# What it does

A web app for a small salon or barbershop. Customers pick a service, a date, and an open time to book online, and double bookings are blocked automatically. The owner logs in to see a daily schedule with the booking count and revenue, can cancel appointments, and can click "Draft reminder" to have AI write a short reminder text for a customer.

## How to install and run

1. Install Python 3.10 or newer.
2. Install the packages: pip install -r requirements.txt
3. Copy .env.example to a new file named .env and fill in the values below.
4. Run the app: python app.py
5. Open http://127.0.0.1:5000

## Environment variables
| Name           | What it is |
| SECRET_KEY     |  A long random string Flask uses to sign login sessions |
| OWNER_PASSWORD | The password for the owner pages (/login) |
| OPENAI_API_KEY | The class OpenAI key, used for reminder messages |