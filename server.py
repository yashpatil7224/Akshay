import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", 10000))

if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", PORT), SimpleHTTPRequestHandler)
    print(f"Serving Akshay & Nikita Wedding Website on port {PORT}")
    server.serve_forever()
