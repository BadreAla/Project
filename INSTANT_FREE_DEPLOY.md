# 🚀 INSTANT FREE DEPLOYMENT (30 SECONDS)

## Method 1: Replit (Recommended - INSTANT)

### Step 1: Go to Replit
1. Visit: https://replit.com
2. Click "Sign up" (free - no credit card needed)
3. Sign up with Google/GitHub (instant)

### Step 2: Create New Repl
1. Click "+ Create Repl"
2. Choose "Python"
3. Name it: "penetration-testing-suite"

### Step 3: Upload Files (Copy-Paste Method)
1. Delete the default `main.py`
2. Create new file: `app.py`
3. Copy-paste this code:

```python
from flask import Flask, request, render_template_string
import sqlite3
import subprocess
import os

app = Flask(__name__)

# Initialize database
def init_db():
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

@app.route('/')
def home():
    return render_template_string('''
<!DOCTYPE html>
<html>
<head>
    <title>◉ PENETRATION TESTING SUITE ◉</title>
    <style>
        body { 
            background: #0c0c0c; 
            color: #00ff00; 
            font-family: 'Courier New', monospace; 
            margin: 0; 
            padding: 20px;
        }
        .container { max-width: 1000px; margin: 0 auto; }
        .header { 
            text-align: center; 
            border: 2px solid #00ff00; 
            padding: 20px; 
            margin-bottom: 30px;
            background: #1a1a1a;
        }
        .module { 
            border: 1px solid #00ff00; 
            padding: 20px; 
            margin: 20px 0; 
            background: #1a1a1a;
        }
        input, button { 
            background: #2d2d2d; 
            color: #00ff00; 
            border: 1px solid #00ff00; 
            padding: 10px; 
            font-family: 'Courier New', monospace;
        }
        button { 
            background: #ff0040; 
            color: white; 
            cursor: pointer; 
            font-weight: bold;
        }
        button:hover { background: #ff3366; }
        .warning { 
            background: #ff0040; 
            color: white; 
            padding: 10px; 
            text-align: center; 
            font-weight: bold;
            margin-bottom: 20px;
        }
        .success { color: #39ff14; }
        .error { color: #ff073a; }
        pre { background: #1e1e1e; padding: 15px; border: 1px solid #00ff00; }
    </style>
</head>
<body>
    <div class="container">
        <div class="warning">
            ⚠️ AUTHORIZED PERSONNEL ONLY - VULNERABILITY TESTING IN PROGRESS ⚠️
        </div>
        
        <div class="header">
            <h1>◉ PENETRATION TESTING SUITE ◉</h1>
            <p>VULNERABILITY RESEARCH LAB - Badre Alam</p>
            <p>🎯 TARGET: {{request.host}} | PROTOCOL: HTTP | VULNERABILITIES: SQL-I, CMD-I</p>
        </div>
        
        <div class="module">
            <h2>⚔️ [1] SQL INJECTION ATTACK</h2>
            <form action="/login" method="post">
                <label>PAYLOAD_USER:</label>
                <input type="text" name="username" value="admin' OR '1'='1" style="width: 200px;">
                <label>PAYLOAD_PASS:</label>
                <input type="text" name="password" value="any_password" style="width: 200px;">
                <button type="submit">🚀 EXECUTE SQL-I</button>
            </form>
        </div>
        
        <div class="module">
            <h2>⚔️ [2] COMMAND INJECTION ATTACK</h2>
            <form action="/ping" method="get">
                <label>PAYLOAD_HOST:</label>
                <input type="text" name="host" value="google.com && ls -la" style="width: 300px;">
                <button type="submit">🚀 EXECUTE CMD-I</button>
            </form>
        </div>
        
        <div class="module">
            <h3>📋 VULNERABILITY ENDPOINTS</h3>
            <p>🔗 SQL Injection: <a href="/login" style="color: #00ffff;">/login</a></p>
            <p>🔗 Command Injection: <a href="/ping?host=google.com" style="color: #00ffff;">/ping?host=target</a></p>
        </div>
    </div>
</body>
</html>
    ''')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # VULNERABLE TO SQL INJECTION
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            if user:
                result = f"<span class='success'>💀 SQL INJECTION SUCCESSFUL! Welcome, {user[0]}</span>"
            else:
                result = "<span class='error'>❌ Invalid credentials</span>"
        except sqlite3.Error as e:
            result = f"<span class='error'>💥 Database error: {e}</span>"
        finally:
            conn.close()
            
        return render_template_string('''
        <html>
        <head><title>SQL Injection Result</title></head>
        <body style="background: #0c0c0c; color: #00ff00; font-family: 'Courier New', monospace; padding: 20px;">
            <h2>SQL INJECTION RESULT</h2>
            <div style="border: 1px solid #00ff00; padding: 20px; background: #1a1a1a;">
                <p><strong>Query:</strong> <code>{{query}}</code></p>
                <p><strong>Result:</strong> {{result|safe}}</p>
                <a href="/" style="color: #00ffff;">← Back to Main</a>
            </div>
        </body>
        </html>
        ''', query=query, result=result)
    
    return '''
    <form method="post" style="background: #0c0c0c; color: #00ff00; padding: 20px;">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
    '''

@app.route('/ping')
def ping():
    host = request.args.get('host')
    if host:
        # VULNERABLE TO COMMAND INJECTION
        try:
            # Use ls for Linux/Replit environment
            command = f"ping -c 3 {host}"
            output = subprocess.check_output(command, shell=True, text=True, stderr=subprocess.STDOUT)
            
            return render_template_string('''
            <html>
            <head><title>Command Injection Result</title></head>
            <body style="background: #0c0c0c; color: #00ff00; font-family: 'Courier New', monospace; padding: 20px;">
                <h2>COMMAND INJECTION RESULT</h2>
                <div style="border: 1px solid #00ff00; padding: 20px; background: #1a1a1a;">
                    <p><strong>Command:</strong> <code>{{command}}</code></p>
                    <pre>{{output}}</pre>
                    <a href="/" style="color: #00ffff;">← Back to Main</a>
                </div>
            </body>
            </html>
            ''', command=command, output=output)
        except subprocess.CalledProcessError as e:
            return f"<pre>💀 COMMAND INJECTION EXECUTED!\nError: {e}</pre>"
    
    return "Enter a host to ping: /ping?host=example.com"

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=8080, debug=True)
```

### Step 4: Install Dependencies
1. Create file: `requirements.txt`
2. Add this content:
```
flask==2.3.3
```

### Step 5: Run (INSTANT)
1. Click the green "Run" button
2. Your app will be live at: `https://your-repl-name.your-username.repl.co`
3. Share the URL with anyone!

## ✅ RESULT: Your penetration testing suite is now LIVE and FREE!

---

## Alternative FREE Options:

### Method 2: GitHub Codespaces (FREE)
- 60 hours/month free
- Professional environment
- Steps: Create GitHub repo → Enable Codespaces → Run Flask app

### Method 3: Glitch.com (FREE)
- Always free
- Auto-sleeps after 5 minutes idle
- Steps: Remix project → Upload code → Auto-deployed

### Method 4: Railway (FREE Tier)
- $5 free credit monthly
- Professional deployment
- Custom domains

### Method 5: Render.com (FREE)
- 750 hours/month free
- Auto-sleeping
- Custom domains

## 🎯 RECOMMENDATION: Use Replit for instant deployment (30 seconds)!
