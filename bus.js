const socket = io('http://192.168.2.8:5000');  // Note: Ensure this URL is correct and matches your server's address

socket.on('connect', function() {
    console.log('Socket.IO connection established');
});

socket.on('message', function(data) {
    console.log('Message from server:', data);
});

socket.on('disconnect', function() {
    console.log('Socket.IO connection closed');
});

document.getElementById('sendDataButton').addEventListener('click', function() {
    socket.send('Hello from the tablet!');
    console.log('Message sent to server: Hello from the tablet!');
});
