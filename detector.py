import psutil
from database import get_connection

SUSPICIOUS = [

    "mimikatz",
    "nc.exe",
    "netcat",
    "meterpreter",
    "powershell",
    "cmd.exe",
    "keylogger",
    "backdoor",
    "reverse_shell",
    "crypto",
    "miner",
    "hacktool",
    "psexec",
    "ncat",
    "hydra",
    "john",
    "aircrack",
    "wireshark"

]


def detect_attacks():

    conn = get_connection()
    cursor = conn.cursor()

    for process in psutil.process_iter(["pid","name"]):

        try:

            name = process.info["name"].lower()

            for threat in SUSPICIOUS:

                if threat in name:

                    cursor.execute("""

                    INSERT INTO alerts(

                        alert_type,
                        severity,
                        description,
                        process_name

                    )

                    VALUES(?,?,?,?)

                    """,

                    (

                        "Suspicious Process",
                        "HIGH",
                        f"Detected {name}",
                        name

                    ))

        except:

            pass

    conn.commit()
    conn.close()