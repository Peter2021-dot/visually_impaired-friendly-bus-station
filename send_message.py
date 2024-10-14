import requests

def send_message(message):
    url = 'http://192.168.2.8:5000'
    payload = {'message': message}
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()  # Raise an exception for HTTP errors
    except requests.exceptions.RequestException as e:
        print(f"Error sending message: {e}")
