import psutil
from mailer import send_alert
from alert_state import sent_alerts
from logger import write_log

# Suspicious process names
SUSPICIOUS_PROCESSES = [
    "powershell.exe",
    "cmd.exe",
    "nc.exe",
    "netcat.exe",
    "mimikatz.exe",
    "psexec.exe",
    "svhost.exe",      # common malware typo
    "ncat.exe",
    "wmic.exe"
]


def detect_attacks():

    alerts = []

    for process in psutil.process_iter(['pid', 'name', 'cpu_percent']):

        try:
            name = process.info['name']

            if not name:
                continue

            name = name.lower()

            if name in SUSPICIOUS_PROCESSES:

                alerts.append({
                    "attack": "Suspicious Process",
                    "method": f"{name} is commonly used in cyber attacks.",
                    "severity": "HIGH",
                    "process": name,
                    "pid": process.info["pid"]
                })
                write_log(
    "HIGH",
    f"Suspicious process detected: {name}"
)

                # Send only one email for each process
                if name not in sent_alerts:

                    send_alert(
                        "safetyhidsalerts@gmail.com",
                        "Suspicious Process",
                        "HIGH",
                        name,
                        f"The process {name} was detected and may indicate malicious activity."
                    )

                    sent_alerts.add(name)

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            pass

    return alerts