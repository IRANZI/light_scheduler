import paho.mqtt.client as mqtt
import json
import serial
import time
from datetime import datetime


try:
    # Try common COM ports (adjust as needed)
    for port in ['COM3', 'COM4', 'COM5', 'COM6']:
        try:
            ser = serial.Serial(port, 9600, timeout=1)
            print(f"Connected to Arduino on {port}")
            break
        except serial.SerialException:
            continue
    else:
        raise serial.SerialException("Could not find Arduino on any COM port")
except Exception as e:
    print(f"Serial connection error: {e}")
    ser = None

# MQTT callbacks
def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker with result code "+str(rc))
    client.subscribe("light/schedule")

# Replace the serial code with simulation
print("Simulation mode - No Arduino connected")

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        on_time = payload['on']
        off_time = payload['off']
        
        print(f"\n=== Received Schedule ===")
        print(f"ON Time: {on_time}")
        print(f"OFF Time: {off_time}")
        print("(Simulated) Would send to Arduino: '1' to turn ON")
        # Add time checking simulation here if needed
        
    except Exception as e:
        print(f"Error: {e}")

# Rest of the MQTT subscriber code remains the same
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

try:
    client.connect("localhost", 1883, 60)
    client.loop_forever()
except KeyboardInterrupt:
    print("Disconnecting...")
    if ser is not None and ser.is_open:
        ser.close()
    client.disconnect()