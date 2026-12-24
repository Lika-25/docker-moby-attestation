from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from datetime import datetime
import os

DATA_FILE = "/data/log.txt"


class GreenBoxHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data = {
            "service": "GreenBox IoT Monitor",
            "temperature_c": 23.5,
            "humidity_pct": 64,
            "soil_moisture_pct": 52,
            "timestamp": timestamp,
        }

        os.makedirs("/data", exist_ok=True)
        with open(DATA_FILE, "a", encoding="utf-8") as f:
            f.write(f"{timestamp} | temp=23.5C hum=64% soil=52%\n")

        self.send_response(200)
        self.send_header("Content-type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))


if __name__ == "__main__":
    print("GreenBox server started on port 8000...")
    HTTPServer(("0.0.0.0", 8000), GreenBoxHandler).serve_forever()