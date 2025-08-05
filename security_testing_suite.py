# --- All-in-One Security Testing GUI (security_testing_suite.py) ---
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import requests
import threading
import time
import subprocess
import sqlite3
from flask import Flask, request

class SecurityTestingSuite:
    def __init__(self, root):
        self.root = root
        self.root.title("Security Testing Suite - Vulnerability Demonstration")
        self.root.geometry("900x700")
        
        self.app = Flask(__name__)
        self.server_thread = None
        self.server_running = False
        
        self.setup_gui()
        self.setup_flask_routes()
        self.init_database()
        
    def setup_gui(self):
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_server_tab()
        self.create_sqli_tab()
        self.create_cmdi_tab()
        self.create_about_tab()
        
    def create_server_tab(self):
        # Server Management Tab
        server_frame = ttk.Frame(self.notebook)
        self.notebook.add(server_frame, text="Server Management")
        
        # Title
        title_label = ttk.Label(server_frame, text="Vulnerable Web Server", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(10, 20))
        
        # Server control frame
        control_frame = ttk.LabelFrame(server_frame, text="Server Control", padding="10")
        control_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        button_frame = ttk.Frame(control_frame)
        button_frame.pack()
        
        self.start_button = ttk.Button(button_frame, text="Start Server", 
                                      command=self.start_server)
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_button = ttk.Button(button_frame, text="Stop Server", 
                                     command=self.stop_server, state="disabled")
        self.stop_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.status_label = ttk.Label(button_frame, text="Server Status: Stopped", 
                                     foreground="red")
        self.status_label.pack(side=tk.LEFT, padx=(20, 0))
        
        # Server info
        info_frame = ttk.LabelFrame(server_frame, text="Server Information", padding="10")
        info_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        info_text = """
        This server contains intentional vulnerabilities for educational purposes:
        
        • SQL Injection vulnerability in /login endpoint
        • Command Injection vulnerability in /ping endpoint
        • Server runs on http://127.0.0.1:5000
        
        ⚠️ WARNING: This is for educational use only. Never deploy in production!
        """
        
        info_label = ttk.Label(info_frame, text=info_text, justify=tk.LEFT)
        info_label.pack()
        
        # Server logs
        logs_frame = ttk.LabelFrame(server_frame, text="Server Logs", padding="10")
        logs_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        self.server_logs = scrolledtext.ScrolledText(logs_frame, height=15)
        self.server_logs.pack(fill=tk.BOTH, expand=True)
        
    def create_sqli_tab(self):
        # SQL Injection Tab
        sqli_frame = ttk.Frame(self.notebook)
        self.notebook.add(sqli_frame, text="SQL Injection")
        
        # Title
        title_label = ttk.Label(sqli_frame, text="SQL Injection Testing", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(10, 20))
        
        # Configuration
        config_frame = ttk.LabelFrame(sqli_frame, text="Configuration", padding="10")
        config_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # URL
        url_frame = ttk.Frame(config_frame)
        url_frame.pack(fill=tk.X)
        
        ttk.Label(url_frame, text="Target URL:").pack(side=tk.LEFT)
        self.sqli_url_entry = ttk.Entry(url_frame, width=50)
        self.sqli_url_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self.sqli_url_entry.insert(0, "http://127.0.0.1:5000/login")
        
        # Payload frame
        payload_frame = ttk.LabelFrame(sqli_frame, text="Payloads", padding="10")
        payload_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Username
        user_frame = ttk.Frame(payload_frame)
        user_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(user_frame, text="Username:", width=12).pack(side=tk.LEFT)
        self.sqli_username_entry = ttk.Entry(user_frame)
        self.sqli_username_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self.sqli_username_entry.insert(0, "admin' OR '1'='1")
        
        # Password
        pass_frame = ttk.Frame(payload_frame)
        pass_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(pass_frame, text="Password:", width=12).pack(side=tk.LEFT)
        self.sqli_password_entry = ttk.Entry(pass_frame)
        self.sqli_password_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self.sqli_password_entry.insert(0, "any_password")
        
        # Buttons
        button_frame = ttk.Frame(sqli_frame)
        button_frame.pack(pady=10)
        
        self.sqli_exploit_button = ttk.Button(button_frame, text="Execute SQL Injection", 
                                             command=self.execute_sqli)
        self.sqli_exploit_button.pack(side=tk.LEFT, padx=5)
        
        self.sqli_clear_button = ttk.Button(button_frame, text="Clear Results", 
                                           command=self.clear_sqli_results)
        self.sqli_clear_button.pack(side=tk.LEFT, padx=5)
        
        # Results
        results_frame = ttk.LabelFrame(sqli_frame, text="Results", padding="10")
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        self.sqli_results = scrolledtext.ScrolledText(results_frame, height=12)
        self.sqli_results.pack(fill=tk.BOTH, expand=True)
        
    def create_cmdi_tab(self):
        # Command Injection Tab
        cmdi_frame = ttk.Frame(self.notebook)
        self.notebook.add(cmdi_frame, text="Command Injection")
        
        # Title
        title_label = ttk.Label(cmdi_frame, text="Command Injection Testing", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(10, 20))
        
        # Configuration
        config_frame = ttk.LabelFrame(cmdi_frame, text="Configuration", padding="10")
        config_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # URL
        url_frame = ttk.Frame(config_frame)
        url_frame.pack(fill=tk.X)
        
        ttk.Label(url_frame, text="Target URL:").pack(side=tk.LEFT)
        self.cmdi_url_entry = ttk.Entry(url_frame, width=50)
        self.cmdi_url_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self.cmdi_url_entry.insert(0, "http://127.0.0.1:5000/ping")
        
        # Payload frame
        payload_frame = ttk.LabelFrame(cmdi_frame, text="Payload", padding="10")
        payload_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Host input
        host_frame = ttk.Frame(payload_frame)
        host_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(host_frame, text="Host:", width=12).pack(side=tk.LEFT)
        self.cmdi_host_entry = ttk.Entry(host_frame)
        self.cmdi_host_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        self.cmdi_host_entry.insert(0, "example.com & dir C:\\")
        
        # Buttons
        button_frame = ttk.Frame(cmdi_frame)
        button_frame.pack(pady=10)
        
        self.cmdi_exploit_button = ttk.Button(button_frame, text="Execute Command Injection", 
                                             command=self.execute_cmdi)
        self.cmdi_exploit_button.pack(side=tk.LEFT, padx=5)
        
        self.cmdi_clear_button = ttk.Button(button_frame, text="Clear Results", 
                                           command=self.clear_cmdi_results)
        self.cmdi_clear_button.pack(side=tk.LEFT, padx=5)
        
        # Results
        results_frame = ttk.LabelFrame(cmdi_frame, text="Results", padding="10")
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        self.cmdi_results = scrolledtext.ScrolledText(results_frame, height=12)
        self.cmdi_results.pack(fill=tk.BOTH, expand=True)
        
    def create_about_tab(self):
        # About Tab
        about_frame = ttk.Frame(self.notebook)
        self.notebook.add(about_frame, text="About")
        
        # Title
        title_label = ttk.Label(about_frame, text="Security Testing Suite", 
                               font=("Arial", 18, "bold"))
        title_label.pack(pady=(20, 10))
        
        # Description
        desc_frame = ttk.LabelFrame(about_frame, text="Description", padding="20")
        desc_frame.pack(fill=tk.X, padx=20, pady=10)
        
        description = """
        This Security Testing Suite is an educational tool designed to demonstrate 
        common web application vulnerabilities in a controlled environment.
        
        Features:
        • Vulnerable Flask web server with intentional security flaws
        • SQL Injection testing interface
        • Command Injection testing interface
        • Real-time server logs and exploit results
        
        Vulnerabilities Demonstrated:
        • SQL Injection (Authentication Bypass)
        • Command Injection (Remote Command Execution)
        
        ⚠️ IMPORTANT SECURITY NOTICE:
        This tool is for educational purposes only. The server contains intentional 
        vulnerabilities and should NEVER be deployed in a production environment 
        or accessible from the internet.
        """
        
        desc_label = ttk.Label(desc_frame, text=description, justify=tk.LEFT, wraplength=500)
        desc_label.pack()
        
        # Usage instructions
        usage_frame = ttk.LabelFrame(about_frame, text="Usage Instructions", padding="20")
        usage_frame.pack(fill=tk.X, padx=20, pady=10)
        
        usage = """
        1. Start the vulnerable server using the "Server Management" tab
        2. Use the "SQL Injection" tab to test authentication bypass
        3. Use the "Command Injection" tab to test command execution
        4. Monitor results and server logs in real-time
        5. Stop the server when finished testing
        """
        
        usage_label = ttk.Label(usage_frame, text=usage, justify=tk.LEFT)
        usage_label.pack()
        
    def setup_flask_routes(self):
        @self.app.route('/login', methods=['GET', 'POST'])
        def login():
            if request.method == 'POST':
                username = request.form.get('username')
                password = request.form.get('password')
                
                # !!! VULNERABLE TO SQL INJECTION !!!
                conn = sqlite3.connect('users.db')
                cursor = conn.cursor()
                query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
                
                self.log_server(f"SQL Query: {query}")
                
                try:
                    cursor.execute(query)
                    user = cursor.fetchone()
                    if user:
                        result = f"Login Successful! Welcome, {user[0]}"
                        self.log_server(f"Login successful for: {user[0]}")
                        return result
                    else:
                        self.log_server("Login failed: Invalid credentials")
                        return "Invalid credentials."
                except sqlite3.Error as e:
                    self.log_server(f"Database error: {e}")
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
        
        @self.app.route('/ping', methods=['GET'])
        def ping():
            host = request.args.get('host')
            if host:
                # !!! VULNERABLE TO COMMAND INJECTION !!!
                command = f"ping -n 4 {host}"
                
                self.log_server(f"Executing command: {command}")
                
                try:
                    output = subprocess.check_output(command, shell=True, text=True)
                    return f"<pre>{output}</pre>"
                except subprocess.CalledProcessError as e:
                    self.log_server(f"Command error: {e}")
                    return f"Error executing command: {e}"
            return "Enter a host to ping: /ping?host=example.com"
    
    def init_database(self):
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
        
    def start_server(self):
        if not self.server_running:
            self.server_thread = threading.Thread(target=self.run_server, daemon=True)
            self.server_thread.start()
            self.server_running = True
            
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.status_label.config(text="Server Status: Running", foreground="green")
            
            self.log_server("Server started on http://127.0.0.1:5000")
            
    def stop_server(self):
        if self.server_running:
            self.server_running = False
            
            self.start_button.config(state="normal")
            self.stop_button.config(state="disabled")
            self.status_label.config(text="Server Status: Stopped", foreground="red")
            
            self.log_server("Server stopped")
            
    def run_server(self):
        try:
            self.app.run(debug=False, port=5000, use_reloader=False)
        except Exception as e:
            self.log_server(f"Server error: {e}")
            
    def execute_sqli(self):
        if not self.server_running:
            messagebox.showwarning("Warning", "Please start the server first!")
            return
            
        thread = threading.Thread(target=self._execute_sqli_thread, daemon=True)
        thread.start()
        
    def _execute_sqli_thread(self):
        try:
            url = self.sqli_url_entry.get()
            username = self.sqli_username_entry.get()
            password = self.sqli_password_entry.get()
            
            self.log_sqli("=== SQL Injection Test ===")
            self.log_sqli(f"Target: {url}")
            self.log_sqli(f"Username: {username}")
            self.log_sqli(f"Password: {password}")
            
            data = {"username": username, "password": password}
            response = requests.post(url, data=data, timeout=5)
            
            self.log_sqli(f"Status: {response.status_code}")
            self.log_sqli(f"Response: {response.text}")
            
            if "Login Successful" in response.text:
                self.log_sqli("🎉 SQL Injection SUCCESSFUL!")
            else:
                self.log_sqli("❌ SQL Injection failed.")
                
        except Exception as e:
            self.log_sqli(f"Error: {e}")
            
    def execute_cmdi(self):
        if not self.server_running:
            messagebox.showwarning("Warning", "Please start the server first!")
            return
            
        thread = threading.Thread(target=self._execute_cmdi_thread, daemon=True)
        thread.start()
        
    def _execute_cmdi_thread(self):
        try:
            url = self.cmdi_url_entry.get()
            host = self.cmdi_host_entry.get()
            
            self.log_cmdi("=== Command Injection Test ===")
            self.log_cmdi(f"Target: {url}")
            self.log_cmdi(f"Host: {host}")
            
            params = {"host": host}
            response = requests.get(url, params=params, timeout=10)
            
            self.log_cmdi(f"Status: {response.status_code}")
            self.log_cmdi(f"Response: {response.text[:500]}...")
            
            if "Directory of C:\\" in response.text:
                self.log_cmdi("🎉 Command Injection SUCCESSFUL!")
            else:
                self.log_cmdi("❌ Command Injection failed.")
                
        except Exception as e:
            self.log_cmdi(f"Error: {e}")
            
    def clear_sqli_results(self):
        self.sqli_results.delete(1.0, tk.END)
        
    def clear_cmdi_results(self):
        self.cmdi_results.delete(1.0, tk.END)
        
    def log_server(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.server_logs.insert(tk.END, f"[{timestamp}] {message}\\n")
        self.server_logs.see(tk.END)
        self.root.update_idletasks()
        
    def log_sqli(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.sqli_results.insert(tk.END, f"[{timestamp}] {message}\\n")
        self.sqli_results.see(tk.END)
        self.root.update_idletasks()
        
    def log_cmdi(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.cmdi_results.insert(tk.END, f"[{timestamp}] {message}\\n")
        self.cmdi_results.see(tk.END)
        self.root.update_idletasks()

if __name__ == '__main__':
    root = tk.Tk()
    app = SecurityTestingSuite(root)
    root.mainloop()
