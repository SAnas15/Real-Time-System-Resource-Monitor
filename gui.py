import tkinter as tk
from tkinter import ttk
import collector
import processes
import charts

REFRESH_MS = 1000


class App:
    def __init__(self, root):
        self.root = root
        root.title("Real Time System Resource Monitor")
        root.geometry("600x600")


        self.cpu_bar, self.cpu_lbl = self._row("CPU", 0)
        self.ram_bar, self.ram_lbl = self._row("RAM", 1)
        self.disk_bar, self.disk_lbl = self._row("Disk (C:)", 2)

        self.net_lbl = ttk.Label(root, text="Network: --")
        self.net_lbl.grid(row=3, column=0, columnspan=3, sticky="w", padx=10, pady=8)

        cols = ("pid", "name", "cpu", "mem")
        self.tree = ttk.Treeview(root, columns=cols, show="headings", height=8)
        for c, w in zip(cols, (60, 240, 70, 70)):
            self.tree.heading(c, text=c.upper())
            self.tree.column(c, width=w)
        self.tree.grid(row=4, column=0, columnspan=3, padx=10, pady=5)

        frame = ttk.Frame(root)
        frame.grid(row=5, column=0, columnspan=3, pady=5)
        self.cpu_chart = charts.LiveChart(frame, "CPU %")
        self.ram_chart = charts.LiveChart(frame, "RAM %", color="tab:green")
        self.cpu_chart.widget.pack(side="left")
        self.ram_chart.widget.pack(side="left")
        collector.get_cpu()          # prime CPU counter
        processes.init_processes()   # prime process counters
        self.update()

    def _row(self, name, r):
        ttk.Label(self.root, text=name, width=10).grid(row=r, column=0, padx=10, pady=6)
        bar = ttk.Progressbar(self.root, length=300, maximum=100)
        bar.grid(row=r, column=1)
        lbl = ttk.Label(self.root, text="--", width=18)
        lbl.grid(row=r, column=2)
        return bar, lbl

    def update(self):
        d = collector.get_all()
        self.cpu_chart.push(d["cpu"])
        self.ram_chart.push(d["ram"]["percent"])

        self.cpu_bar["value"] = d["cpu"]
        self.cpu_lbl.config(text=f"{d['cpu']}%")

        r = d["ram"]
        self.ram_bar["value"] = r["percent"]
        self.ram_lbl.config(text=f"{r['percent']}% ({r['used_gb']}/{r['total_gb']} GB)")

        k = d["disk"]
        self.disk_bar["value"] = k["percent"]
        self.disk_lbl.config(text=f"{k['percent']}% ({k['used_gb']}/{k['total_gb']} GB)")

        n = d["net"]
        self.net_lbl.config(text=f"Network: ↑ {n['up_kbps']} KB/s   ↓ {n['down_kbps']} KB/s")

        self.tree.delete(*self.tree.get_children())
        for p in processes.get_top_processes(8):
            self.tree.insert("", "end", values=(p["pid"], p["name"], p["cpu"], p["mem"]))

        self.root.after(REFRESH_MS, self.update)