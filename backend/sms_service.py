from twilio.rest import Client

def send_sms(phone, message):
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
        return None