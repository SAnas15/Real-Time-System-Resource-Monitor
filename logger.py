import csv
import os
from datetime import datetime

LOG_DIR = "logs"
FIELDS = ["time", "cpu", "ram", "disk", "up_kbps", "down_kbps"]


class Logger:
    def __init__(self):
        os.makedirs(LOG_DIR, exist_ok=True)
        name = datetime.now().strftime("log_%Y-%m-%d_%H-%M-%S.csv")
        self.path = os.path.join(LOG_DIR, name)
        with open(self.path, "w", newline="") as f:
            csv.writer(f).writerow(FIELDS)

    def log(self, d):
        try:
            with open(self.path, "a", newline="") as f:
                csv.writer(f).writerow([
                    datetime.now().strftime("%H:%M:%S"),
                    d["cpu"], d["ram"]["percent"], d["disk"]["percent"],
                    d["net"]["up_kbps"], d["net"]["down_kbps"],
                ])
            return True
        except OSError:  # PermissionError is a subclass
            return False