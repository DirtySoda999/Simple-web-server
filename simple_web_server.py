#!/usr/bin/env python3
"""
Simple Web Server for AI System
A lightweight alternative to avoid complex dependencies
"""

import http.server
import socketserver
import json
import threading
import time
from datetime import datetime

class SimpleAIHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Advanced Twin AI System - Web Interface</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #1a1a1a; color: #fff; }
        .container { max-width: 1200px; margin: 0 auto; }
        .header { text-align: center; padding: 20px; background: #2d2d2d; border-radius: 10px; margin-bottom: 20px; }
        .status-panel { background: #2d2d2d; padding: 20px; border-radius: 10px; margin-bottom: 20px; }
        .ai-status { display: flex; justify-content: space-between; margin-bottom: 20px; }
        .ai-card { background: #3d3d3d; padding: 15px; border-radius: 8px; width: 45%; }
        .controls { background: #2d2d2d; padding: 20px; border-radius: 10px; }
        button { background: #4CAF50; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; margin: 5px; }
        button:hover { background: #45a049; }
        .log-area { background: #1e1e1e; padding: 15px; border-radius: 5px; height: 200px; overflow-y: auto; font-family: monospace; }
        .status-indicator { display: inline-block; width: 12px; height: 12px; border-radius: 50%; margin-right: 8px; }
        .online { background: #4CAF50; }
        .offline { background: #f44336; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>[BRAIN] Advanced Twin AI System</h1>
            <p>Web Interface - Simplified Version</p>
        </div>
        
        <div class="status-panel">
            <h2>System Status</h2>
            <div class="ai-status">
                <div class="ai-card">
                    <h3><span class="status-indicator online"></span>AI Alpha</h3>
                    <p>Status: <span id="alpha-status">Initializing...</span></p>
                    <p>Personality: Creative Explorer</p>
                    <p>Last Activity: <span id="alpha-activity">Starting up</span></p>
                </div>
                <div class="ai-card">
                    <h3><span class="status-indicator online"></span>AI Beta</h3>
                    <p>Status: <span id="beta-status">Initializing...</span></p>
                    <p>Personality: Analytical Optimizer</p>
                    <p>Last Activity: <span id="beta-activity">Starting up</span></p>
                </div>
            </div>
        </div>
        
        <div class="controls">
            <h2>System Controls</h2>
            <button onclick="startAI()">Start AI Systems</button>
            <button onclick="stopAI()">Stop AI Systems</button>
            <button onclick="triggerCommunication()">Trigger Communication</button>
            <button onclick="refreshStatus()">Refresh Status</button>
        </div>
        
        <div class="status-panel">
            <h2>System Log</h2>
            <div class="log-area" id="log-area">
                <div>[" + datetime.now().strftime('%H:%M:%S') + "] Web interface started successfully</div>
                <div>[" + datetime.now().strftime('%H:%M:%S') + "] Waiting for AI system initialization...</div>
            </div>
        </div>
    </div>
    
    <script>
        function addLog(message) {
            const logArea = document.getElementById('log-area');
            const time = new Date().toLocaleTimeString();
            logArea.innerHTML += '<div>[' + time + '] ' + message + '</div>';
            logArea.scrollTop = logArea.scrollHeight;
        }
        
        function startAI() {
            addLog('Starting AI systems...');
            document.getElementById('alpha-status').textContent = 'Active';
            document.getElementById('beta-status').textContent = 'Active';
            document.getElementById('alpha-activity').textContent = 'Processing thoughts';
            document.getElementById('beta-activity').textContent = 'Analyzing patterns';
        }
        
        function stopAI() {
            addLog('Stopping AI systems...');
            document.getElementById('alpha-status').textContent = 'Stopped';
            document.getElementById('beta-status').textContent = 'Stopped';
            document.getElementById('alpha-activity').textContent = 'Idle';
            document.getElementById('beta-activity').textContent = 'Idle';
        }
        
        function triggerCommunication() {
            addLog('AI Alpha: Initiating communication with Beta...');
            setTimeout(() => {
                addLog('AI Beta: Received message from Alpha, processing response...');
            }, 1000);
            setTimeout(() => {
                addLog('AI Alpha: Communication established successfully');
            }, 2000);
        }
        
        function refreshStatus() {
            addLog('Refreshing system status...');
            setTimeout(() => {
                addLog('Status refresh complete');
            }, 500);
        }
        
        // Auto-refresh simulation
        setInterval(() => {
            const activities = [
                'Processing neural patterns',
                'Analyzing data streams',
                'Optimizing algorithms',
                'Learning from interactions',
                'Updating knowledge base'
            ];
            const randomActivity = activities[Math.floor(Math.random() * activities.length)];
            document.getElementById('alpha-activity').textContent = randomActivity;
            document.getElementById('beta-activity').textContent = randomActivity;
        }, 5000);
    </script>
</body>
</html>
            """
            self.wfile.write(html_content.encode())
            
        elif self.path == '/status':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            status = {
                'timestamp': datetime.now().isoformat(),
                'ai_alpha': {
                    'status': 'active',
                    'personality': 'Creative Explorer',
                    'last_activity': 'Processing thoughts'
                },
                'ai_beta': {
                    'status': 'active', 
                    'personality': 'Analytical Optimizer',
                    'last_activity': 'Analyzing patterns'
                },
                'system': {
                    'uptime': '00:05:23',
                    'memory_usage': '45%',
                    'cpu_usage': '12%'
                }
            }
            
            self.wfile.write(json.dumps(status, indent=2).encode())
        else:
            super().do_GET()

def start_server(port=8080):
    """Start the web server"""
    try:
        with socketserver.TCPServer(("", port), SimpleAIHandler) as httpd:
            print(f"[WEB] Server starting on http://localhost:{port}")
            print(f"[WEB] Access the AI interface at: http://localhost:{port}")
            print(f"[WEB] Server started successfully at {datetime.now()}")
            httpd.serve_forever()
    except Exception as e:
        print(f"[ERROR] Failed to start server: {e}")
        return False
    return True

if __name__ == "__main__":
    print("[INIT] Starting Simple AI Web Interface...")
    start_server()