import utils.clients
import utils.http_session
import utils.transport
import utils.session
import asyncio
import websockets
import json
import subprocess
from datetime import datetime

async def handle_schedule(websocket):
    try:
        async for message in websocket:
            try:
                schedule = json.loads(message)
                on_time = schedule['onTime']
                off_time = schedule['offTime']
                
                try:
                    datetime.strptime(on_time, '%H:%M')
                    datetime.strptime(off_time, '%H:%M')
                except ValueError:
                    response = {'success': False, 'message': 'Invalid time format. Use HH:MM'}
                    await websocket.send(json.dumps(response))
                    continue
                
                mqtt_message = json.dumps({'on': on_time, 'off': off_time})
                subprocess.run([
                    'mosquitto_pub',
                    '-h', 'localhost',
                    '-t', 'light/schedule',
                    '-m', mqtt_message
                ])
                
                response = {'success': True, 'message': f'Schedule set: ON at {on_time}, OFF at {off_time}'}
                await websocket.send(json.dumps(response))
                
            except json.JSONDecodeError:
                response = {'success': False, 'message': 'Invalid JSON format'}
                await websocket.send(json.dumps(response))
            except KeyError:
                response = {'success': False, 'message': 'Missing required fields (onTime, offTime)'}
                await websocket.send(json.dumps(response))
                
    except websockets.exceptions.ConnectionClosed:
        print("Client disconnected normally")
    except Exception as e:
        print(f"Connection handler error: {e}")

async def main():
    async with websockets.serve(handle_schedule, "localhost", 8765):
        print("WebSocket server started at ws://localhost:8765")
        await asyncio.Future()  # Run forever

if __name__ == "__main__":
    asyncio.run(main())