function addOption(select, value, label) {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = label;
    select.appendChild(option);
}

const bookForm = document.getElementById("book-form");

if (bookForm) {
    const nameInput = document.getElementById("name");
    const emailInput = document.getElementById("email");
    const serviceSelect = document.getElementById("service_id");
    const dateInput = document.getElementById("date");
    const timeSelect = document.getElementById("start_time");
    const errorBox = document.getElementById("form-errors");

    async function loadSlots() {
        timeSelect.innerHTML = "";

        if (serviceSelect.value === "" || dateInput.value === "") {
            addOption(timeSelect, "", "Choose a service and date first");
            return;
        }

        try {
            const response = await fetch("/api/slots?date=" + dateInput.value + "&service_id=" + serviceSelect.value);
            const result = await response.json();

            if (!response.ok) {
                addOption(timeSelect, "", result.error);
                return;
            }
            if (result.slots.length === 0) {
                addOption(timeSelect, "", "No times available that day");
                return;
            }

            addOption(timeSelect, "", "Choose a time");
            for (const slot of result.slots) {
                addOption(timeSelect, slot.value, slot.label);
            }

            if (timeSelect.dataset.selected !== "") {
                timeSelect.value = timeSelect.dataset.selected;
                timeSelect.dataset.selected = "";
            }
        } catch (error) {
            addOption(timeSelect, "", "Could not load times. Please try again.");
        }
    }

    serviceSelect.addEventListener("change", loadSlots);
    dateInput.addEventListener("change", loadSlots);
    loadSlots();

    bookForm.addEventListener("submit", function (event) {
        const errors = [];
        const email = emailInput.value.trim();

        if (nameInput.value.trim().length < 2) {
            errors.push("Please enter your name (at least 2 characters).");
        }
        if (email.indexOf("@") === -1 || email.indexOf(" ") !== -1) {
            errors.push("Please enter a valid email address.");
        }
        if (serviceSelect.value === "") {
            errors.push("Please choose a service.");
        }
        if (dateInput.value === "") {
            errors.push("Please choose a date.");
        }
        if (timeSelect.value === "") {
            errors.push("Please choose a time.");
        }

        if (errors.length > 0) {
            event.preventDefault();  
            errorBox.innerHTML = "";
            const list = document.createElement("ul");
            for (const message of errors) {
                const item = document.createElement("li");
                item.textContent = message;
                list.appendChild(item);
            }
            errorBox.appendChild(list);
            errorBox.hidden = false;
        }
    });
}

const reminderBox = document.getElementById("reminder-box");

if (reminderBox) {
    const reminderName = document.getElementById("reminder-name");
    const reminderText = document.getElementById("reminder-text");
    const reminderNote = document.getElementById("reminder-note");

    const buttons = document.querySelectorAll(".reminder-btn");
    for (const button of buttons) {
        button.addEventListener("click", async function () {
            button.disabled = true;
            reminderName.textContent = button.dataset.name;
            reminderText.value = "Writing the reminder...";
            reminderNote.textContent = "";
            reminderBox.hidden = false;

            try {
                const response = await fetch("/appointments/" + button.dataset.id + "/reminder", { method: "POST" });
                const result = await response.json();

                if (!response.ok) {
                    reminderText.value = "";
                    reminderNote.textContent = result.error;
                } else {
                    reminderText.value = result.message;
                    if (result.ai_used) {
                        reminderNote.textContent = "Written by AI.";
                    } else {
                        reminderNote.textContent = "The AI service was unavailable, so a standard message was used.";
                    }
                }
            } catch (error) {
                reminderText.value = "";
                reminderNote.textContent = "Could not reach the server. Please try again.";
            }

            button.disabled = false;
        });
    }
}
