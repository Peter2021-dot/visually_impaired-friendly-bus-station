import serial
import pyttsx3
import requests

# Set up serial connection
ser = serial.Serial('COM12', 9600)  # Adjust COM port as needed

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Define the server URLs
server_url_bus1 = 'http://192.168.2.8:5000/Button-pressed'
server_url_bus2 = 'http://140.138.244.227:8000/Button-pressed'  # Adjust this URL for Bus 2

# Variable to keep track of the last bus that came
last_bus = None

def send_post_request(message):
    global last_bus
    try:
        if last_bus == "Bus 1":
            url = server_url_bus1
        elif last_bus == "Bus 2":
            url = server_url_bus2
        else:
            print("No bus has come yet. Cannot send message.")
            return

        response = requests.post(url, json={"message": message})
        if response.status_code == 200:
            print(f"Message sent successfully to {last_bus}:", message)
        else:
            print(f"Failed to send message to {last_bus}. Status code:", response.status_code)
    except Exception as e:
        print("Error sending message:", str(e))

def process_message(message):
    global last_bus
    if "Button pressed" in message:
        send_post_request("Button pressed")
    elif "Bus 1 is coming" in message:
        last_bus = "Bus 1"
        engine.say("Bus 1 is coming")
        engine.runAndWait()
    elif "Bus 2 is coming" in message:
        last_bus = "Bus 2"
        engine.say("Bus 2 is coming")
        engine.runAndWait()

while True:
    if ser.in_waiting > 0:
        message = ser.readline().decode('utf-8').strip()
        process_message(message)
