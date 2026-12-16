from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class LiveChart:
    def __init__(self, parent, title, maxlen=60, ymax=100, color="tab:blue"):
        self.data = deque([float("nan")] * maxlen, maxlen=maxlen)  # rolling buffer
        self.fig = Figure(figsize=(3.4, 2), dpi=80)
        ax = self.fig.add_subplot(111)
        ax.set_title(title, fontsize=9)
        ax.set_ylim(0, ymax)
        ax.set_xlim(0, maxlen - 1)
        ax.grid(True, alpha=0.3)
        (self.line,) = ax.plot(range(maxlen), list(self.data), color=color)
        self.fig.tight_layout()
        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.widget = self.canvas.get_tk_widget()

    def push(self, value):
        self.data.append(value)  # oldest value drops automatically
        self.line.set_ydata(list(self.data))
        self.canvas.draw_idle()