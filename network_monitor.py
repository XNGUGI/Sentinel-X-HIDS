import psutil


def get_network_connections():

    connections = []

    for conn in psutil.net_connections(kind="inet"):

        try:
            pid = conn.pid

            if pid is None:
                continue

            process = psutil.Process(pid)

            connections.append({

                "process": process.name(),

                "pid": pid,

                "local": f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else "",

                "remote": f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else "Not Connected",

                "status": conn.status

            })

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            pass

    return connections