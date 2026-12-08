import time
from collections import deque
from dataclasses import dataclass

import psutil


@dataclass()
class Sample:
    timestamp: float
    cpu: float
    memory: float
    disk: float
    net_sent: float
    net_recv: float


class ResourceMonitor:
    def __init__(self, max_samples=120):
        self.history = deque(maxlen=max_samples)
        self._last_net = psutil.net_io_counters()
        self._last_net_time = time.time()
        psutil.cpu_percent(interval=None)

    def sample(self):
        now = time.time()

        cpu = psutil.cpu_percent(interval=None)
        memory = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent

        net = psutil.net_io_counters()
        elapsed = now - self._last_net_time
        if elapsed <= 0:
            elapsed = 1e-6
        net_sent = (net.bytes_sent - self._last_net.bytes_sent) / elapsed
        net_recv = (net.bytes_recv - self._last_net.bytes_recv) / elapsed
        self._last_net = net
        self._last_net_time = now

        reading = Sample(
            timestamp=now,
            cpu=cpu,
            memory=memory,
            disk=disk,
            net_sent=net_sent,
            net_recv=net_recv,
        )
        self.history.append(reading)
        return reading
