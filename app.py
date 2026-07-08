import os
import platform
import socket
from datetime import datetime

from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)


@app.route("/")
def home():
    server_info = {
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "python_version": platform.python_version(),
        "environment": os.getenv("APP_ENV", "Production"),
        "time": datetime.now().strftime("%d %B %Y %I:%M:%S %p"),
    }

    return render_template("index.html", server_info=server_info)


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Flask Production API",
        "hostname": socket.gethostname(),
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


@app.route("/about")
def about():
    return jsonify({
        "project": "Flask Production Deployment",
        "server": "AWS EC2",
        "web_server": "Nginx",
        "application_server": "Gunicorn",
        "communication": "Unix Socket",
        "language": "Python",
        "framework": "Flask"
    })


# -------------------------
# Start Flask Development Server
# -------------------------
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
