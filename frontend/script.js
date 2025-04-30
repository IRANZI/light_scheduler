let socket; // Changed from const to let
let reconnectAttempts = 0;
const maxReconnectAttempts = 5;

function connect() {
    socket = new WebSocket('ws://localhost:8765');
    
    socket.onopen = function(e) {
        console.log('Connected to WebSocket server');
        reconnectAttempts = 0;
        document.getElementById('status').textContent = 'Connected to server';
        document.getElementById('status').style.color = 'green';
    };

    socket.onmessage = function(event) {
        try {
            const response = JSON.parse(event.data);
            const statusDiv = document.getElementById('status');
            statusDiv.textContent = response.message;
            statusDiv.style.backgroundColor = response.success ? '#dff0d8' : '#f2dede';
            statusDiv.style.color = response.success ? '#3c763d' : '#a94442';
        } catch (e) {
            console.error('Error parsing message:', e);
        }
    };

    socket.onclose = function(event) {
        const statusDiv = document.getElementById('status');
        statusDiv.textContent = 'Disconnected. Attempting to reconnect...';
        statusDiv.style.color = 'orange';
        
        if (reconnectAttempts < maxReconnectAttempts) {
            reconnectAttempts++;
            console.log(`Reconnect attempt ${reconnectAttempts}/${maxReconnectAttempts}`);
            setTimeout(connect, 1000 * reconnectAttempts);
        } else {
            statusDiv.textContent = 'Failed to reconnect. Please refresh the page.';
            statusDiv.style.color = 'red';
        }
    };

    socket.onerror = function(error) {
        console.error('WebSocket error:', error);
        document.getElementById('status').textContent = 'Connection error';
        document.getElementById('status').style.color = 'red';
    };
}

// Initialize connection when page loads
document.addEventListener('DOMContentLoaded', function() {
    connect();
    
    document.getElementById('scheduleForm').addEventListener('submit', function(e) {
        e.preventDefault();
        
        if (!socket || socket.readyState !== WebSocket.OPEN) {
            alert('Not connected to server. Please wait...');
            return;
        }
        
        const onTime = document.getElementById('onTime').value;
        const offTime = document.getElementById('offTime').value;
        
        if (!onTime || !offTime) {
            alert('Please enter both ON and OFF times');
            return;
        }

        const schedule = {
            onTime: onTime,
            offTime: offTime
        };

        socket.send(JSON.stringify(schedule));
    });
});