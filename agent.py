import platform
import socket
import psutil
import requests
import time

SERVER = "http://127.0.0.1:5000/api/heartbeat"


def get_system_data():

    return {
        "hostname": socket.gethostname(),
        "ip": socket.gethostbyname(socket.gethostname()),
        "os": platform.system() + " " + platform.release(),
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "processes": len(psutil.pids())
    }


while True:

    try:

        data = get_system_data()

        requests.post(SERVER, json=data, timeout=5)

        print("Heartbeat sent")

    except Exception as e:

        print(e)

    time.sleep(10)