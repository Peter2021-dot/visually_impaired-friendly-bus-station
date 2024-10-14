from flask import Flask, render_template
from flask_socketio import SocketIO, send, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

# Route to serve bus.html
@app.route('/')
def index():
    return render_template('bus.html')

@socketio.on('connect')
def handle_connect():
    print('Client connected')
    send("Welcome to the WebSocket server!", broadcast=True)

@socketio.on('message')
def handle_message(message):
    print(f"Received message from client: {message}")
    send("Message received!", broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
