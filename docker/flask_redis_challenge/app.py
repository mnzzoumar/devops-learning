from flask import Flask
import redis

app = Flask(__name__)

@app.route('/')
def greet():
    return "Hey!"

@app.route('/count')
def counter():
    client = redis.Redis(host="redis", port=6379)
    visits = client.incr("count")
    return str(visits)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)