from flask import Flask
import os

app = Flask(__name__)
os.makedirs("/data", exist_ok=True)
FILE = "/data/visits.txt"

@app.route("/")
def home():
    count = int(open(FILE).read()) if os.path.exists(FILE) else 0
    count += 1
    open(FILE, "w").write(str(count))
    return f"Hello from auto pipeline trigger from GITHUB Visits: {count} (pod: {os.environ.get('HOSTNAME')})\n"

app.run(host="0.0.0.0", port=5000)
