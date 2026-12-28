import os
import time

from flask import Flask
import redis

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True,
    socket_connect_timeout=2,
    socket_timeout=2,
)

@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response

@app.route("/health")
def health():
    try:
        redis_client.ping()
        return {"status": "healthy"}, 200
    except redis.RedisError:
        return {"status": "unhealthy"}, 503

@app.route("/")
def home():
    retries = 5

    for attempt in range(retries):
        try:
            visits = redis_client.incr("visits")

            return f"""
            <h1>Docker Compose Portfolio App</h1>
            <p>Welcome! This app is running in a container.</p>
            <p>Total visits: {visits}</p>
            """

        except redis.RedisError:
            if attempt == retries - 1:
                return "Redis is temporarily unavailable. Please try again.", 503

            time.sleep(1)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
