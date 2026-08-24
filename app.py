from flask import Flask
import redis
import os

app = Flask(__name__)

# Connect to Redis container using environment variables
r = redis.Redis(
    host=os.getenv('REDIS_HOST', 'redis'),
    port=6379,
    password=os.getenv('REDIS_PASSWORD', ''),
    decode_responses=True
)

@app.route('/')
def home():
    return "<h1>Welcome to the Flask + Redis App! </h1><p>Go to <a href='/count'>/count</a> to see the visit counter.</p>"

@app.route('/count')
def count():
    visits = r.incr('visit_count')  # Increments by 1, returns new value
    return f"<h1>Visit Count: {visits}</h1><p>Refresh the page to count again!</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)