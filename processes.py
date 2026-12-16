import psutil


def init_processes():
    """Call once at startup so CPU % readings are valid."""
    for p in psutil.process_iter():
        try:
            p.cpu_percent(None)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass


def get_top_processes(n=5, sort_by="cpu"):
    procs = []
    cores = psutil.cpu_count()
    for p in psutil.process_iter(["pid", "name", "memory_percent"]):
        try:
            if p.info["pid"] == 0:  # skip System Idle Process
                continue
            cpu = p.cpu_percent(None) / cores  # normalize to 0-100
            procs.append({
                "pid": p.info["pid"],
                "name": p.info["name"],
                "cpu": round(cpu, 1),
                "mem": round(p.info["memory_percent"] or 0, 1),
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    key = "cpu" if sort_by == "cpu" else "mem"
    return sorted(procs, key=lambda x: x[key], reverse=True)[:n]


if __name__ == "__main__":
    import time
    init_processes()
    while True:
        time.sleep(1)
        for p in get_top_processes():
            print(p)
        print("-" * 30)