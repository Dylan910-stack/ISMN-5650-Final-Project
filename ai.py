from openai import OpenAI
import config


def write_reminder(first_name, service_name, date_text, time_text):
    prompt = (
        f"Write a friendly text message reminder, under 40 words, for a customer of {config.BUSINESS_NAME}. "
        f"Customer first name: {first_name}. Service: {service_name}. "
        f"Date: {date_text}. Time: {time_text}. "
        "Do not add any details that were not given. Do not use emojis."
    )

    try:
        client = OpenAI(api_key=config.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model=config.AI_MODEL,
            messages=[
                {"role": "system", "content": "You write short, polite appointment reminders for small businesses."},
                {"role": "user", "content": prompt},
            ],
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return None
