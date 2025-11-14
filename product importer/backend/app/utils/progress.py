
import redis
r = redis.Redis(host='localhost', port=6379, db=0)

def set_progress(task_id, value):
    r.set(task_id, value)

def get_progress(task_id):
    val = r.get(task_id)
    return int(val) if val else 0
