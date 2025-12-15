# server.py
from http.server import SimpleHTTPRequestHandler, HTTPServer
import subprocess
import os
from urllib.parse import urlparse, parse_qs

BASE_DIR = os.path.dirname(__file__)
WEB_DIR = os.path.join(BASE_DIR, "web")

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)

        # ===== CAPTURE =====
        if path == "/capture":
            nama = qs.get("nama", [""])[0]
            if not nama:
                self.respond("Nama tidak boleh kosong")
                return

            # JALANKAN & TUNGGU SAMPAI SELESAI
            subprocess.run(["python", "capture.py", nama], cwd=BASE_DIR)
            subprocess.run(["python", "training.py"], cwd=BASE_DIR)

            self.respond(f"Capture {nama} selesai")

        # ===== ABSEN =====
        elif path == "/absen":
            # recognize.py akan return nama via stdout
            result = subprocess.run(
                ["python", "recognize.py"],
                cwd=BASE_DIR,
                capture_output=True,
                text=True
            )

            nama = result.stdout.strip()
            if nama:
                self.respond(f"Anda {nama} sudah absen")
            else:
                self.respond("Wajah tidak dikenali")

        else:
            super().do_GET()

    def respond(self, msg):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(msg.encode())

if __name__ == "__main__":
    print("🌐 Web running di http://localhost:8000")
    HTTPServer(("localhost", 8000), Handler).serve_forever()
