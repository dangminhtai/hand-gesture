# Script dan vao tab Programming cua SBC-PT trong Packet Tracer

from gpio import *
from time import *
from tcp import *

HOST_IP = "127.0.0.1"
HOST_PORT = 5000

LIGHT_SLOT = 0
FAN_SLOT = 1

def onConnect(client):
    print("TCP Connected!")

def onReceive(client, data):
    msg = data.strip()
    print("Received: " + msg)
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

print("Creating client...")
client = TCPClient()
print("Registering callback...")
client.onReceive(onReceive)
print("Connecting to " + HOST_IP + ":" + str(HOST_PORT) + "...")
client.connect(HOST_IP, HOST_PORT)
print("Connect called. Waiting for data...")

while True:
    delay(1000)
