# Security Testing Suite - GUI Version

## Overview
This project has been converted to use GUI interfaces for all components. The GUI applications provide user-friendly interfaces for vulnerability testing and demonstration.

## GUI Applications

### 1. **security_testing_suite.py** - All-in-One Solution
The main GUI application that combines all functionality:
- **Server Management Tab**: Start/stop vulnerable server with real-time logs
- **SQL Injection Tab**: Test authentication bypass attacks
- **Command Injection Tab**: Test remote command execution
- **About Tab**: Documentation and usage instructions

### 2. **app_gui.py** - Standalone Server GUI
Dedicated GUI for the vulnerable web server:
- Server control (start/stop)
- Built-in testing tools for both vulnerabilities
- Real-time results display
- Status monitoring

### 3. **exploit_cmd_injection_gui.py** - Command Injection Tool
Specialized GUI for command injection testing:
- Configurable payloads
- Multiple command separators (&, ;, &&, ||, |)
- Real-time payload preview
- Connection testing
- Detailed results analysis

### 4. **exploit_sqli_gui.py** - SQL Injection Tool
Specialized GUI for SQL injection testing:
- Pre-built payload library
- Multiple attack types (bypass, union, custom)
- Payload presets
- Connection testing
- Success/failure detection

## Features Added in GUI Version

### Enhanced User Experience
- **Tabbed Interfaces**: Organized functionality into logical tabs
- **Real-time Logging**: Live updates of server activity and exploit results
- **Progress Indicators**: Visual feedback during exploit execution
- **Connection Testing**: Verify server availability before attacks
- **Payload Libraries**: Pre-built payloads for common attack vectors

### Improved Functionality
- **Threaded Operations**: Non-blocking GUI with background execution
- **Error Handling**: Comprehensive error detection and user feedback
- **Results Management**: Clear, timestamped results with easy clearing
- **Configuration Options**: Editable URLs, payloads, and attack parameters

### Educational Features
- **Step-by-step Guidance**: Clear instructions and explanations
- **Success Indicators**: Visual confirmation of successful exploits
- **Detailed Logging**: Complete request/response information
- **Safety Warnings**: Clear warnings about educational use only

## Installation

1. **Install Python dependencies:**
   ```powershell
   pip install -r requirements_gui.txt
   ```

2. **tkinter is included with Python** - no additional GUI framework needed

## Usage Instructions

### Quick Start (Recommended)
```powershell
python security_testing_suite.py
```
This launches the all-in-one interface with everything you need.

### Individual Components
```powershell
# Server only
python app_gui.py

# SQL Injection testing only
python exploit_sqli_gui.py

# Command Injection testing only
python exploit_cmd_injection_gui.py
```

## How to Use

1. **Start the Application**: Run `security_testing_suite.py`
2. **Start Server**: Go to "Server Management" tab and click "Start Server"
3. **Test SQL Injection**: 
   - Switch to "SQL Injection" tab
   - Use default payload or customize
   - Click "Execute SQL Injection"
4. **Test Command Injection**:
   - Switch to "Command Injection" tab
   - Use default payload or customize
   - Click "Execute Command Injection"
5. **Monitor Results**: View real-time logs and results in each tab

## Security Improvements in GUI Version

- **Input Validation**: Basic validation on GUI inputs
- **Timeout Controls**: Prevents hanging on failed connections
- **Error Isolation**: Errors don't crash the entire application
- **Resource Management**: Proper cleanup of threads and connections

## Educational Value

The GUI version enhances learning by:
- **Visual Feedback**: Clear indication of attack success/failure
- **Interactive Learning**: Hands-on experimentation with payloads
- **Real-time Monitoring**: See exactly what happens during attacks
- **Structured Testing**: Organized workflow for systematic testing

## File Structure
```
c:\Project\
├── security_testing_suite.py      # Main all-in-one GUI application
├── app_gui.py                      # Standalone server GUI
├── exploit_cmd_injection_gui.py    # Command injection testing GUI
├── exploit_sqli_gui.py            # SQL injection testing GUI
├── requirements_gui.txt            # GUI version dependencies
├── app.py                         # Original CLI server
├── exploit_cmd_injection.py       # Original CLI exploit (fixed)
├── exploit_sqli.py               # Original CLI exploit
└── requirements.txt              # Original dependencies
```

## Notes
- All original CLI versions are preserved for comparison
- GUI applications are fully self-contained
- No additional GUI framework installation required (uses tkinter)
- Cross-platform compatible (Windows, Mac, Linux)
- Educational warnings and safety notices included throughout
