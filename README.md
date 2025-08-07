# Simple Web Server

## What It Is
A lightweight web interface for AI systems with a dark themed dashboard. Provides system monitoring and control capabilities without complex dependencies.

## What It Can Do
* Create a web based dashboard for AI system monitoring
* Display system status with visual indicators (online/offline)
* Provide controls for AI system management
* Show real time log display area
* Serve static content and handle basic HTTP requests
* Use only built in Python HTTP server (no external dependencies)
* Responsive design that works on desktop and mobile

## How To Use

### Basic Usage
```bash
python simple_web_server.py
```

### Requirements
* Python 3.6+
* No external dependencies (uses built in http.server)
* Web browser to access the interface

### Access the Interface
* Open your web browser
* Go to `http://localhost:8080`
* The dashboard will load automatically

### What You'll See
* Dark themed interface with status panels
* AI system status indicators
* Control buttons for system management
* Real time log area
* System information display

### Customization
* Edit the HTML template in the script to change appearance
* Modify the port by changing the port parameter
* Add new endpoints by extending the handler class
* Customize the CSS styling for different themes

### Features
* Status indicators show online/offline states
* Log area displays system messages
* Control buttons for starting/stopping processes
* Responsive design adapts to screen size
* Clean, professional appearance

### Tips
* Perfect for monitoring AI systems or other Python applications
* Can be extended to show real data from your systems
* Use as a template for building custom web interfaces
* Lightweight alternative to complex web frameworks
* Great for local development and testing

### Troubleshooting
* If port 8080 is busy, change the port number in the script
* Check firewall settings if you can't access from other devices
* Make sure Python has permission to bind to the port
* Use Ctrl+C to stop the server