from redis import Redis
from rq import Queue

redis_conn = Redis(host="redis", port=6379, db=0)
prediction_queue = Queue("prediction", connection=redis_conn)