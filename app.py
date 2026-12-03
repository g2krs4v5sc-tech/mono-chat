import sqlite3
from datetime import datetime
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mono-secret-key-2026'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

DB_NAME = 'chat.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            text TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT username, text, timestamp FROM messages ORDER BY id ASC LIMIT 200')
    rows = c.fetchall()
    conn.close()
    
    history = [{'username': r[0], 'text': r[1], 'timestamp': r[2]} for r in rows]
    emit('load_history', history)

@socketio.on('send_message')
def handle_message(data):
    username = data.get('username', 'Гость').strip()[:20]
    text = data.get('text', '').strip()[:1000]
    
    if not text or not username:
        return
        
    timestamp = datetime.now().strftime('%H:%M')
    
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('INSERT INTO messages (username, text, timestamp) VALUES (?, ?, ?)',
              (username, text, timestamp))
    conn.commit()
    conn.close()
    
    emit('new_message', {
        'username': username,
        'text': text,
        'timestamp': timestamp
    }, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
