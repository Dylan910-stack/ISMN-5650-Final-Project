from datetime import date
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import config
import business
import validators

if not config.SECRET_KEY or not config.OWNER_PASSWORD:
    raise SystemExit("Missing SECRET_KEY or OWNER_PASSWORD. Copy .env.example to .env and fill them in.")

app = Flask(__name__)
app.secret_key = config.SECRET_KEY                       
app.jinja_env.globals["business_name"] = config.BUSINESS_NAME   


@app.route("/")
def home():
    return render_template("index.html", services=config.SERVICES)


@app.route("/book", methods=["GET", "POST"])
def book():
    today = date.today().isoformat()

    if request.method == "POST":
        errors = validators.validate_booking(request.form)

        if len(errors) == 0:
            appointment, error = business.book_appointment(
                request.form["name"].strip(),
                request.form["email"].strip(),
                int(request.form["service_id"]),
                request.form["date"],
                request.form["start_time"],
            )
            if appointment is not None:
                business.add_labels(appointment)
                return render_template("confirmation.html", appointment=appointment)
            errors.append(error)

        return render_template("book.html", errors=errors, form=request.form,
                               services=config.SERVICES, today=today), 400

    return render_template("book.html", errors=[], form={}, services=config.SERVICES, today=today)


@app.route("/api/slots")
def api_slots():
    day = request.args.get("date", "")
    service_id = request.args.get("service_id", "")

    error = validators.validate_slot_request(day, service_id)
    if error is not None:
        return jsonify({"error": error}), 400

    options = []
    for slot in business.get_available_slots(day, int(service_id)):
        options.append({"value": slot, "label": business.to_12_hour(slot)})
    return jsonify({"slots": options})

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form.get("password", "") == config.OWNER_PASSWORD:
            session["owner"] = True
            return redirect(url_for("schedule"))
        return render_template("login.html", error="Wrong password. Please try again."), 401
    return render_template("login.html", error=None)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/schedule")
def schedule():
    if not session.get("owner"):
        return redirect(url_for("login"))

    day = request.args.get("date", date.today().isoformat())
    if not validators.is_valid_date(day):
        day = date.today().isoformat()

    return render_template("schedule.html", day=day, schedule=business.daily_schedule(day))


@app.route("/appointments/<int:appointment_id>/cancel", methods=["POST"])
def cancel(appointment_id):
    if not session.get("owner"):
        return redirect(url_for("login"))

    appointment = business.cancel_appointment(appointment_id)
    if appointment is None:
        return redirect(url_for("schedule"))
    return redirect(url_for("schedule", date=appointment["date"]))


@app.route("/appointments/<int:appointment_id>/reminder", methods=["POST"])
def reminder(appointment_id):
    if not session.get("owner"):
        return jsonify({"error": "Please log in first."}), 401

    result = business.make_reminder(appointment_id)
    if result is None:
        return jsonify({"error": "Appointment not found."}), 404
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
