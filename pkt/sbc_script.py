# Script nay dan vao tab Programming cua SBC-PT trong Packet Tracer
# Chinh HOST_IP thanh IP cua may tinh dang chay Python
# Chinh LIGHT_SLOT va FAN_SLOT theo so slot thuc te trong PT

from gpio import *
from time import *

HOST_IP = "192.168.1.100"
HOST_PORT = 5000

LIGHT_SLOT = 0
FAN_SLOT = 1

def main():
    client = openTCPConnection(HOST_IP, HOST_PORT)
    if client == -1:
        return

    while True:
        data = readTCPMessage(client)
        if data:
            msg = data.strip()
            if msg == "LIGHT_ON":
                customWrite(LIGHT_SLOT, 1)
            elif msg == "LIGHT_OFF":
                customWrite(LIGHT_SLOT, 0)
            elif msg == "FAN_OFF":
                customWrite(FAN_SLOT, 0)
            elif msg == "FAN_1":
                customWrite(FAN_SLOT, 85)
            elif msg == "FAN_2":
                customWrite(FAN_SLOT, 170)
            elif msg == "FAN_3":
                customWrite(FAN_SLOT, 255)
        delay(100)

main()
