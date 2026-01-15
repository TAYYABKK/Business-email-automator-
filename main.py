import smtplib
from email.message import EmailMessage
import datetime



class EmailAutomator:
    def __init__(self, sender_email):
        self.sender_email = sender_email
        self.log_file = "mail_log.txt"

    def create_message(self, receiver_email, receiver_name, subject):
        msg = EmailMessage()
        msg['Subject'] = subject
        msg['From'] = self.sender_email
        msg['To'] = receiver_email

        body = f"""Hi {receiver_name},

I hope you're doing well. I noticed your business processes and realized that our automation solutions could save you 10+ hours a week.

Would you be open to a quick 5-minute chat?

Best regards,

Automations Expert

"""

        msg.set_content(body)
        return msg



    def send_bulk(self, contacts):

        print(f" Starting Bulk Email Engine [{datetime.datetime.now()}] ---")

        for contact in contacts:

            try:

                print(f" Preparing email for: {contact['name']} ({contact['email']})")

                print(f"Status: Ready to send")

            except Exception as e:

                print(f" Failed for {contact['name']}: {e}")

        print(" All tasks completed ")



if __name__ == "__main__":

    # Sample Client Data

    prospects = [

        {"name": "Zain", "email": "zain@example.com"},

        {"name": "John Doe", "email": "john.doe@business.com"},

        {"name": "Alice Smith", "email": "alice@startup.io"}

    ]



    automator = EmailAutomator("your-business@email.com")

    automator.send_bulk(prospects)