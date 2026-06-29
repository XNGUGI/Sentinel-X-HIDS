import smtplib
from email.mime.text import MIMEText

SENDER_EMAIL = "safetyhidsalerts@gmail.com"
APP_PASSWORD = "xkqe edcz llol mylf"


def send_alert(receiver_email, attack, severity, process, description):
    subject = f"HIDS ALERT - {severity}"

    body = f"""
HOST-BASED INTRUSION DETECTION SYSTEM

Attack Detected: {attack}

Severity: {severity}

Process: {process}

Description:
{description}

Recommended Action:
- Investigate the process.
- Disconnect the machine if necessary.
- Run a malware scan immediately.
"""

    message = MIMEText(body)
    message["Subject"] = subject
    message["From"] = SENDER_EMAIL
    message["To"] = receiver_email

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(message)

    print("Email alert sent successfully.")