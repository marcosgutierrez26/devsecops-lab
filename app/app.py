import os
import shutil
from flask import Flask, jsonify

app = Flask(__name__)


def clasificar(uso):
    if uso >= 90:
        return "CRITICAL"
    elif uso >= 80:
        return "WARNING"
    else:
        return "normal"


@app.route("/")
def home():
    return jsonify({"message": "DevOps Lab API", "status": "ok"})


@app.route("/disk")
def disk():
    total, used, free = shutil.disk_usage("/")
    percent = used / total * 100
    return jsonify({
        "total_gb": round(total / (1024 ** 3), 2),
        "used_gb": round(used / (1024 ** 3), 2),
        "usage_percent": round(percent, 1),
        "level": clasificar(percent),
    })

@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "not found"}), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error": "method not allowed"}), 405


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "internal server error"}), 500

if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=5000)
