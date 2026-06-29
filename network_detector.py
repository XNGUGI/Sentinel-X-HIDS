import psutil

# Ports commonly used by reverse shells and malware
SUSPICIOUS_PORTS = [
    4444,
    5555,
    6666,
    7777,
    8080,
    1337,
    9001
]

# Suspicious processes
SUSPICIOUS_PROCESSES = [
    "powershell.exe",
    "cmd.exe",
    "python.exe",
    "nc.exe",
    "netcat.exe",
    "ncat.exe",
    "wmic.exe",
    "mimikatz.exe",
    "psexec.exe"
]


def detect_network_attacks():

    alerts = []

    for conn in psutil.net_connections(kind="inet"):

        try:

            if conn.pid is None:
                continue

            process = psutil.Process(conn.pid)
            process_name = process.name().lower()

            remote_ip = ""
            remote_port = ""

            if conn.raddr:
                remote_ip = conn.raddr.ip
                remote_port = conn.raddr.port

            attack = None
            severity = "LOW"

            # Reverse shell ports
            if remote_port in SUSPICIOUS_PORTS:

                attack = "Possible Reverse Shell"

                severity = "HIGH"

            # Suspicious process communicating
            elif process_name in SUSPICIOUS_PROCESSES:

                attack = "Suspicious Network Activity"

                severity = "MEDIUM"

            if attack:

                alerts.append({

                    "attack": attack,

                    "method": f"{process_name} connected to {remote_ip}:{remote_port}",

                    "severity": severity,

                    "process": process_name,

                    "pid": conn.pid

                })

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            pass

    return alerts