import os
import socket
import redis
from flask import Flask

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "inconnue")
base = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379,
                   socket_connect_timeout=2)

@app.route("/")
def index():
    try:
        n = base.incr("visites")
    except redis.exceptions.ConnectionError:
        return f"Conteneur {socket.gethostname()} : base Redis injoignable\n", 503
    return f"Bonjour depuis le conteneur {socket.gethostname()} (version {VERSION}) - visites : {n}\n"

@app.route("/health")
def health():
    return "OK\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
