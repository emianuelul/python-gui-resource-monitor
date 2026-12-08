import tkinter as tk
from tkinter import ttk

import matplotlib

matplotlib.use("TkAgg")
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from monitor import ResourceMonitor

REFRESH_MS = 250
WINDOW_SAMPLES = 60


class MonitorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Resource Monitor")
        self.root.geometry("820x640")

        self.monitor = ResourceMonitor(max_samples=WINDOW_SAMPLES)

        self._build_stats_panel()
        self._build_graphs()

        self._refresh()

    def _build_stats_panel(self):

        panel = ttk.Frame(self.root, padding=10)
        panel.pack(side=tk.TOP, fill=tk.X)

        self.stat_vars = {
            "CPU": tk.StringVar(value="--"),
            "Memory": tk.StringVar(value="--"),
            "Disk": tk.StringVar(value="--"),
            "Network": tk.StringVar(value="--"),
        }

        for col, (name, var) in enumerate(self.stat_vars.items()):
            box = ttk.Frame(panel, relief="groove", padding=8)
            box.grid(row=0, column=col, padx=5, sticky="ew")
            panel.columnconfigure(col, weight=1)
            ttk.Label(box, text=name, font=("TkDefaultFont", 10, "bold")).pack()
            ttk.Label(box, textvariable=var, font=("TkDefaultFont", 12)).pack()

    def _build_graphs(self):

        self.fig = Figure(figsize=(8, 5), dpi=100)
        self.fig.subplots_adjust(hspace=0.6)

        self.ax_cpu = self.fig.add_subplot(311)
        self.ax_mem = self.fig.add_subplot(312)
        self.ax_net = self.fig.add_subplot(313)

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(
            side=tk.BOTTOM, fill=tk.BOTH, expand=True, padx=10, pady=10
        )

    def _refresh(self):

        self.monitor.sample()
        self._update_stats()
        self._update_graphs()
        self.root.after(REFRESH_MS, self._refresh)

    def _update_stats(self):
        s = self.monitor.history[-1]
        self.stat_vars["CPU"].set(f"{s.cpu:.1f} %")
        self.stat_vars["Memory"].set(f"{s.memory:.1f} %")
        self.stat_vars["Disk"].set(f"{s.disk:.1f} %")
        self.stat_vars["Network"].set(
            f"\u2191 {s.net_sent / 1024:.0f}  \u2193 {s.net_recv / 1024:.0f} KB/s"
        )

    def _update_graphs(self):
        history = list(self.monitor.history)
        now = history[-1].timestamp
        xs = [s.timestamp - now for s in history]

        self.ax_cpu.clear()
        self.ax_cpu.plot(xs, [s.cpu for s in history], color="tab:red")
        self.ax_cpu.set_title("CPU usage (%)")
        self.ax_cpu.set_ylim(0, 100)

        self.ax_mem.clear()
        self.ax_mem.plot(
            xs, [s.memory for s in history], color="tab:blue", label="Memory"
        )
        self.ax_mem.plot(xs, [s.disk for s in history], color="tab:green", label="Disk")
        self.ax_mem.set_title("Memory & Disk usage (%)")
        self.ax_mem.set_ylim(0, 100)
        self.ax_mem.legend(loc="upper left", fontsize=8)

        self.ax_net.clear()
        self.ax_net.plot(
            xs, [s.net_sent / 1024 for s in history], color="tab:orange", label="Up"
        )
        self.ax_net.plot(
            xs, [s.net_recv / 1024 for s in history], color="tab:purple", label="Down"
        )
        self.ax_net.set_title("Network (KB/s)")
        self.ax_net.set_xlabel("seconds ago")
        self.ax_net.legend(loc="upper left", fontsize=8)

        self.canvas.draw()


def main():
    root = tk.Tk()
    MonitorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
