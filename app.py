# --- Vulnerable Flask Web Application (app.py) ---
from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# Very basic and VULNERABLE login (DO NOT USE IN PRODUCTION!)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # !!! VULNERABLE TO SQL INJECTION !!!
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        print(f"Executing query: {query}") # For demonstration of the injected query
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            if user:
                return "Login Successful! Welcome, " + user[0]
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

# Example of a command injection vulnerability
@app.route('/ping', methods=['GET'])
def ping():
    host = request.args.get('host')
    if host:
        # !!! VULNERABLE TO COMMAND INJECTION !!!
        # Windows-compatible ping command
        command = f"ping -n 4 {host}"
        try:
            import subprocess
            output = subprocess.check_output(command, shell=True, text=True)
            return f"<pre>{output}</pre>"
        except subprocess.CalledProcessError as e:
            return f"Error executing command: {e}"
    return "Enter a host to ping: /ping?host=example.com"


if __name__ == '__main__':
    # Initialize a dummy database for the SQL Injection example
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

    app.run(debug=True, port=5000)