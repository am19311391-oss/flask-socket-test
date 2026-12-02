from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config["SECRET_KEY"] = "test-secret"

socketio = SocketIO(
    app,
    cors_allowed_origins="*"
)


@app.route("/")
def index():
    return render_template("index.html")


@socketio.on("connect")
def handle_connect():
    print("Client connected")

    emit("server_message", {
        "message": "Socket.IO connected successfully!"
    })


@socketio.on("disconnect")
def handle_disconnect():
    print("Client disconnected")


@socketio.on("message")
def handle_message(data):
    print("Client:", data)

    emit("server_message", {
        "message": f"Server received: {data}"
    })


if __name__ == "__main__":
    socketio.run(
        app,
        host="0.0.0.0",
        port=5000,
        allow_unsafe_werkzeug=True
    )
