import os 
from flask import Flask 
from redis import Redis, RedisError

app = Flask(__name__)

# Conecta ao servidor Redis
# O nome 'redis-server' é o nome do serviço no Docker Compose

redis = Redis(host="redis-server", db=0, socket_connect_timeout=2, socket_timeout=2, decode_responses=True)

@app.route("/")
def hello():
    try:
        visits = redis.incr("counter")
    except RedisError:
        visits = "<i>não foi possível conectar ao Redis, tente novamente.</i>"

    html = "<h3>Olá, Mundo!</h3>" \
           "<b>Visitas:</b> {visits}"
    return html.format(visits=visits)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)