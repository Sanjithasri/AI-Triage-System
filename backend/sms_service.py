import os
from twilio.rest import Client

# Twilio credentials are read from environment variables so they are never
# hard-coded or committed to the repository. Configure these in your
# deployment platform's secrets/environment settings (see .env.example).
ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_NUMBER = os.environ.get("TWILIO_PHONE_NUMBER")


def send_sms(phone, message):
    if not ACCOUNT_SID or not AUTH_TOKEN or not TWILIO_NUMBER:
        raise RuntimeError(
            "SMS is not configured: set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN "
            "and TWILIO_PHONE_NUMBER as environment variables to enable SMS."
        )

    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)

        sms = client.messages.create(
            body=message,
            from_=TWILIO_NUMBER,
            to=phone
        )

        return sms.sid   # return real SID

    except Exception as e:
        print("SMS sending failed:", e)
        raise