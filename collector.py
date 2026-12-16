import psutil
import time

_last_net = psutil.net_io_counters()
_last_time = time.time()


def get_cpu():
    return psutil.cpu_percent(interval=None)


def get_cpu_per_core():
    return psutil.cpu_percent(interval=None, percpu=True)


def get_ram():
    m = psutil.virtual_memory()
    return {
        "percent": m.percent,
        "used_gb": round(m.used / 1024**3, 2),
        "total_gb": round(m.total / 1024**3, 2),
    }


def get_disk():
    d = psutil.disk_usage("C:\\")
    return {
        "percent": d.percent,
        "used_gb": round(d.used / 1024**3, 2),
        "total_gb": round(d.total / 1024**3, 2),
    }


def get_network():
    global _last_net, _last_time
    now = psutil.net_io_counters()
    if now is None or _last_net is None:
        return {"up_kbps": 0.0, "down_kbps": 0.0}
    t = time.time()
    dt = max(t - _last_time, 0.001)
    up = (now.bytes_sent - _last_net.bytes_sent) / dt / 1024
    down = (now.bytes_recv - _last_net.bytes_recv) / dt / 1024
    _last_net, _last_time = now, t
    return {"up_kbps": round(up, 1), "down_kbps": round(down, 1)}


def get_all():
    return {
        "cpu": get_cpu(),
        "ram": get_ram(),
        "disk": get_disk(),
        "net": get_network(),
    }


if __name__ == "__main__":
    psutil.cpu_percent()  # prime the counter
    while True:
        time.sleep(1)
        print(get_all())