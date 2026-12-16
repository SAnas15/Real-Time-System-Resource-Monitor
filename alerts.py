THRESHOLDS = {"cpu": 90, "ram": 90, "disk": 90}


def check(data):
    """Returns a list of warning strings (empty if all OK)."""
    warnings = []
    if data["cpu"] >= THRESHOLDS["cpu"]:
        warnings.append(f"High CPU: {data['cpu']}%")
    if data["ram"]["percent"] >= THRESHOLDS["ram"]:
        warnings.append(f"High RAM: {data['ram']['percent']}%")
    if data["disk"]["percent"] >= THRESHOLDS["disk"]:
        warnings.append(f"Disk almost full: {data['disk']['percent']}%")
    return warnings