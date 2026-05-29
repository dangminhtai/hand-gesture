import socket
import threading

IOT_PORT = 5000

ACTION_TO_CMD = {
    "Bat den": "LIGHT_ON",
    "Tat den": "LIGHT_OFF",
    "Tat quat": "FAN_OFF",
    "Quat so 1": "FAN_1",
    "Quat so 2": "FAN_2",
    "Quat so 3": "FAN_3",
}


class IoTController:
    def __init__(self, host="0.0.0.0", port=IOT_PORT):
        self.client = None
        self.connected = False
        self.last_cmd = None
        self.device_state = {"light": False, "fan": 0}

        self._server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._server.bind((host, port))
        self._server.listen(1)
        self._server.settimeout(1)

        self._thread = threading.Thread(target=self._accept_loop, daemon=True)
        self._thread.start()

    def _accept_loop(self):
        while True:
            try:
                self.client, addr = self._server.accept()
                self.connected = True
                print(f"[IoT] PT connected: {addr[0]}")
            except socket.timeout:
                continue
            except OSError:
                break

    def send_action(self, action):
        cmd = ACTION_TO_CMD.get(action)
        if not cmd or cmd == self.last_cmd:
            return

        self.last_cmd = cmd
        self._update_state(cmd)

        if not self.connected or not self.client:
            return
        try:
            self.client.sendall((cmd + "\n").encode())
            print(f"[IoT] >> {cmd}")
        except (BrokenPipeError, ConnectionResetError, OSError):
            self.connected = False
            self.client = None

    def _update_state(self, cmd):
        state_map = {
            "LIGHT_ON": ("light", True),
            "LIGHT_OFF": ("light", False),
            "FAN_OFF": ("fan", 0),
            "FAN_1": ("fan", 1),
            "FAN_2": ("fan", 2),
            "FAN_3": ("fan", 3),
        }
        key, val = state_map.get(cmd, (None, None))
        if key:
            self.device_state[key] = val

    def get_status_text(self):
        light = "ON" if self.device_state["light"] else "OFF"
        fan = self.device_state["fan"]
        fan_str = f"Toc do {fan}" if fan > 0 else "OFF"
        return f"Den: {light} | Quat: {fan_str}"

    def disconnect(self):
        if self.client:
            self.client.close()
        self._server.close()
