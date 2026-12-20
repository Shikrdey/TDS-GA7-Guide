"""Connect to a running Juice Shop and print solved challenges + flags.
Run:  uv run --with "python-socketio[client]" --with websocket-client flags.py
"""
import sys, time, socketio

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:3000"
sio = socketio.Client()
seen = {}


@sio.on("challenge solved")
def solved(data):
    seen[data["name"]] = data["flag"]


sio.connect(URL, transports=["polling", "websocket"])
time.sleep(2)
sio.disconnect()
for name, flag in sorted(seen.items()):
    print(f"{name}: {flag}")
print(f"{len(seen)} solved")
