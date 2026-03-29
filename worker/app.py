import redis
import time
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
QUEUE_NAME = os.getenv("QUEUE_NAME", "job-queue")

logging.info(f"Connecting to Redis at {REDIS_HOST}:{REDIS_PORT}")

r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

logging.info(f"Worker started. Listening on queue: '{QUEUE_NAME}'")

while True:
    # BLPOP = Blocking Left POP
    # Waits up to 5 seconds for a job to appear
    # Returns: (queue_name, job_value) or None if timeout
    result = r.blpop(QUEUE_NAME, timeout=5)

    if result:
        _, job = result
        logging.info(f"[RECEIVED] Job: {job}")
        time.sleep(2)                          # simulate real work
        logging.info(f"[DONE]     Job: {job}")
    else:
        logging.info("[IDLE] No jobs in queue. Waiting...")
