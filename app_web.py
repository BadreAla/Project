# --- Vulnerable Flask Web Application (Web Version) ---
from flask import Flask, request, render_template_string, jsonify
import sqlite3
import subprocess
import time
import logging
import os

# Suppress Flask logging
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

app = Flask(__name__)

# Initialize database
def init_database():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT
        )
    ''')
    cursor.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('admin', 'password123')")
    conn.commit()
    conn.close()

init_database()

# HTML Template with Hacker Theme
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>◉ PENETRATION TESTING SUITE ◉ - Vulnerability Research Lab Badre Alam</title>
    <style>
        body {
            background-color: #0c0c0c;
            color: #d4d4d4;
            font-family: 'Courier New', monospace;
            margin: 0;
            padding: 20px;
        }
        .header {
            color: #00ff00;
            text-align: center;
            border: 2px solid #00ff00;
            padding: 20px;
            margin-bottom: 20px;
            background-color: #1a1a1a;
        }
        .warning {
            background-color: #ff0040;
            color: white;
            text-align: center;
            padding: 10px;
            margin-bottom: 20px;
            font-weight: bold;
        }
        .section {
            border: 1px solid #00ff00;
            margin: 20px 0;
            padding: 20px;
            background-color: #1a1a1a;
        }
        .section h2 {
            color: #00ff00;
            margin-top: 0;
        }
        input[type="text"], input[type="password"] {
            background-color: #1e1e1e;
            color: #d4d4d4;
            border: 1px solid #00ff00;
            padding: 8px;
            margin: 5px;
            font-family: 'Courier New', monospace;
        }
        button {
            background-color: #ff0040;
            color: white;
            border: none;
            padding: 10px 20px;
            margin: 5px;
            cursor: pointer;
            font-family: 'Courier New', monospace;
            font-weight: bold;
        }
        button:hover {
            background-color: #ff4070;
        }
        .success { color: #39ff14; }
        .error { color: #ff073a; }
        .info { color: #00ffff; }
        .terminal {
            background-color: #1e1e1e;
            padding: 15px;
            margin: 10px 0;
            border: 1px solid #00ff00;
            max-height: 300px;
            overflow-y: auto;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>◉ PENETRATION TESTING SUITE ◉</h1>
        <h2>VULNERABILITY RESEARCH LAB - Badre Alam</h2>
        <pre>
╔══════════════════════════════════════════════════════════════════════════════════╗
║  ██████╗ ███████╗███╗   ██╗    ████████╗███████╗███████╗████████╗██╗███╗   ██╗ ║
║  ██╔══██╗██╔════╝████╗  ██║    ╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝██║████╗  ██║ ║
║  ██████╔╝█████╗  ██╔██╗ ██║       ██║   █████╗  ███████╗   ██║   ██║██╔██╗ ██║ ║
║  ██╔═══╝ ██╔══╝  ██║╚██╗██║       ██║   ██╔══╝  ╚════██║   ██║   ██║██║╚██╗██║ ║
║  ██║     ███████╗██║ ╚████║       ██║   ███████╗███████║   ██║   ██║██║ ╚████║ ║
║  ╚═╝     ╚══════╝╚═╝  ╚═══╝       ╚═╝   ╚══════╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═══╝ ║
╚══════════════════════════════════════════════════════════════════════════════════╝
        </pre>
    </div>

    <div class="warning">
        ⚠️ AUTHORIZED PERSONNEL ONLY - VULNERABILITY TESTING IN PROGRESS ⚠️
    </div>

    <div class="section">
        <h2>🔧 SERVER STATUS</h2>
        <p class="success">✅ TARGET SERVER ONLINE</p>
        <p class="info">📡 URL: {{ request.url_root }}</p>
        <p class="info">🎯 VULNERABILITIES: SQL-I, CMD-I</p>
    </div>

    <div class="section">
        <h2>⚔️ [1] SQL INJECTION ATTACK</h2>
        <form method="post" action="/test_sql">
            <p>
                <label>PAYLOAD_USER:</label>
                <input type="text" name="username" value="admin' OR '1'='1" style="width: 200px;">
                
                <label>PAYLOAD_PASS:</label>
                <input type="text" name="password" value="any_password" style="width: 200px;">
                
                <button type="submit">🚀 EXECUTE SQL-I</button>
            </p>
        </form>
        {% if sql_result %}
        <div class="terminal">
            <strong>{{ sql_result|safe }}</strong>
        </div>
        {% endif %}
    </div>

    <div class="section">
        <h2>⚔️ [2] COMMAND INJECTION ATTACK</h2>
        <form method="post" action="/test_cmd">
            <p>
                <label>PAYLOAD_HOST:</label>
                <input type="text" name="host" value="google.com & dir" style="width: 300px;">
                <button type="submit">🚀 EXECUTE CMD-I</button>
            </p>
        </form>
        {% if cmd_result %}
        <div class="terminal">
            <strong>{{ cmd_result|safe }}</strong>
        </div>
        {% endif %}
    </div>

    <div class="section">
        <h2>🛡️ DIRECT VULNERABILITY ACCESS</h2>
        <p><a href="/login" style="color: #00ffff;">SQL Injection Endpoint: /login</a></p>
        <p><a href="/ping?host=google.com" style="color: #00ffff;">Command Injection Endpoint: /ping</a></p>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # !!! VULNERABLE TO SQL INJECTION !!!
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            if user:
                return f"Login Successful! Welcome, {user[0]}"
            else:
                return "Invalid credentials."
        except sqlite3.Error as e:
            return f"Database error: {e}"
        finally:
            conn.close()
    return '''
        <form method="post">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''

@app.route('/ping', methods=['GET'])
def ping():
    host = request.args.get('host')
    if host:
        # !!! VULNERABLE TO COMMAND INJECTION !!!
        command = f"ping -c 3 {host}" if os.name != 'nt' else f"ping -n 3 {host}"
        
        try:
            output = subprocess.check_output(command, shell=True, text=True, timeout=10)
            return f"<pre>{output}</pre>"
        except subprocess.CalledProcessError as e:
            return f"Error executing command: {e}"
        except subprocess.TimeoutExpired:
            return "Command timed out"
    return "Enter a host to ping: /ping?host=example.com"

@app.route('/test_sql', methods=['POST'])
def test_sql():
    username = request.form.get('username')
    password = request.form.get('password')
    
    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        
        cursor.execute(query)
        user = cursor.fetchone()
        
        if user:
            result = f'<span class="success">💀 SQL INJECTION SUCCESSFUL! 💀</span><br>'
            result += f'<span class="info">Query: {query}</span><br>'
            result += f'<span class="success">🎯 Authentication bypassed! Welcome, {user[0]}</span>'
        else:
            result = f'<span class="error">❌ SQL INJECTION FAILED</span><br>'
            result += f'<span class="info">Query: {query}</span><br>'
            result += f'<span class="error">🛡️ Target appears secure</span>'
            
        conn.close()
        
    except Exception as e:
        result = f'<span class="error">🔥 ERROR: {e}</span>'
    
    return render_template_string(HTML_TEMPLATE, sql_result=result)

@app.route('/test_cmd', methods=['POST'])
def test_cmd():
    host = request.form.get('host')
    
    try:
        command = f"ping -c 2 {host}" if os.name != 'nt' else f"ping -n 2 {host}"
        output = subprocess.check_output(command, shell=True, text=True, timeout=10)
        
        if "Directory of" in output or "ls:" in output or "ping" in output:
            result = f'<span class="success">💀 COMMAND INJECTION SUCCESSFUL! 💀</span><br>'
            result += f'<span class="info">Command: {command}</span><br>'
            result += f'<span class="success">🎯 Remote command execution achieved</span><br>'
            result += f'<pre>{output}</pre>'
        else:
            result = f'<span class="error">❌ COMMAND INJECTION FAILED</span><br>'
            result += f'<span class="info">Command: {command}</span>'
            
    except Exception as e:
        result = f'<span class="error">🔥 NETWORK ERROR: {e}</span>'
    
    return render_template_string(HTML_TEMPLATE, cmd_result=result)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
