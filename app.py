from flask import Flask
import os

app = Flask(__name__)
os.makedirs("/data", exist_ok=True)
FILE = "/data/visits.txt"

GREETING = os.environ.get("GREETING", "Hello")
API_KEY_LOADED = "yes" if os.environ.get("API_KEY") else "no"

@app.route("/")
def home():
    count = int(open(FILE).read()) if os.path.exists(FILE) else 0
    count += 1
    open(FILE, "w").write(str(count))
    return f"{GREETING} Visits: {count} (pod: {os.environ.get('HOSTNAME')}) | API key loaded: {API_KEY_LOADED}\n"

app.run(host="0.0.0.0", port=5000)
