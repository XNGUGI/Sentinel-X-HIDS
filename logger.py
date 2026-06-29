from datetime import datetime

LOG_FILE = "system_logs.txt"


def write_log(level, message):

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a") as file:

        file.write(f"[{now}] {level}: {message}\n")