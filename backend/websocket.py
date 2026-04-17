from backend.app import socketio


# ================= SOCKET EVENTS =================

@socketio.on("connect")
def handle_connect():
    print("Client connected")

@socketio.on("disconnect")
def handle_disconnect():
    print("Client disconnected")
