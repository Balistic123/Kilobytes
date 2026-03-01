import http.server
import socketserver
import datetime
import os

PORT = 8030
# Termux-specific path
FILE_PATH = os.path.expanduser("~/LOLAL/index.html")

class RawMonitor(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] [CONN] Switch hit Termux server")
        try:
            if os.path.exists(FILE_PATH):
                with open(FILE_PATH, "rb") as f:
                    self.send_response(200)
                    self.send_header("Content-type", "text/html")
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.end_headers()
                    self.wfile.write(f.read())
            else:
                self.send_error(404, "index.html not found in ~/LOLAL/")
        except Exception as e:
            print(f"Error: {e}")

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode('utf-8', errors='ignore')
        
        # Color logging for visibility in Termux
        if "DATA_FOUND" in post_data:
            print(f"\033[92m[!!! LEAK !!!] {post_data}\033[0m")
        else:
            print(f"[LOG] {post_data}")
            
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

    def log_message(self, format, *args): return

print(f"--- TERMUX MONITOR ACTIVE ON PORT {PORT} ---")
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), RawMonitor) as httpd:
    httpd.serve_forever()