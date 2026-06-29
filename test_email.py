from mailer import send_alert

send_alert(
    "safetyhidsalerts@gmail.com",
    "TEST ATTACK",
    "HIGH",
    "python.exe",
    "This is a test email from the HIDS system."
)