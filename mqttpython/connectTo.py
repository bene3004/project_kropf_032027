#Conncection details:
#Address: h361efc0.aka.eu-central-1.emqxsl.com
#MQTT over TLS/SSL Port: 8883
import random

from paho.mqtt import client as mqtt_client

broker = 'h361efc0.aka.eu-central-1.emqxsl.com'
port = 8883
topic = 'python/mqtt'
client_id = f'python-mqtt-{random.randint(0, 1000)}'
username = 'bene'
password = 'cavvy974€'

def connect_mqtt():
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT Broker!")
        else:
            print("Failed to connect, return code %d\n", rc)
    # Set Connecting Client ID
    client = mqtt_client.Client(client_id)
    # Set CA certificate
    client.tls_set(ca_certs='./server-ca.crt')
    client.username_pw_set(username, password)
    client.on_connect = on_connect
    client.connect(broker, port)
    return client