from redis import Redis
from rq import SimpleWorker, Queue

redis_conn = Redis(host="redis", port=6379, db=0)
queue = Queue("prediction", connection=redis_conn)

if __name__ == "__main__":
    worker = SimpleWorker([queue], connection=redis_conn)
    worker.work()