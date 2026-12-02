import eventlet
eventlet.monkey_patch() # این خط باید حتماً بالاترین خط کد باشد

import os
from flask import Flask, render_template_string
from flask_socketio import SocketIO, send

app = Flask(__name__)
app.config['SECRET_KEY'] = 'railway_secret_key'

# فعال‌سازی WebSocket واقعی با استفاده از eventlet
socketio = SocketIO(app, async_mode='eventlet', cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('message')
def handle_message(msg):
    send("کاربر: " + msg, broadcast=True)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host='0.0.0.0', port=port, allow_unsafe_werkzeug=True)  # اضافه کردن allow_unsafe_werkzeug برای جلوگیری از هشدار در Railway
