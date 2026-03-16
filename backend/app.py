#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()
        self.wfile.write("Hello from Effective Mobile!".encode())

if __name__ == '__main__':

    server_address = ('0.0.0.0', 8080)
    server = HTTPServer(server_address, Handler)
    print('Starting server on port 8080')
    server.serve_forever()
