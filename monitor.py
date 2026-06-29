import psutil


def get_system_info():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "processes": len(psutil.pids()),
        "connections": len(psutil.net_connections())
    }


def get_running_processes():
    processes = []

    for process in psutil.process_iter(
        ['pid', 'name', 'cpu_percent', 'memory_percent']
    ):

        try:
            processes.append({
                "pid": process.info['pid'],
                "name": process.info['name'],
                "cpu": process.info['cpu_percent'],
                "memory": round(process.info['memory_percent'], 2)
            })

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            pass

    return processes