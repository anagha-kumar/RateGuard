import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


if __name__ == "__main__":
    try:
        redis_client.ping()
        print("Connected to Redis successfully.")
    except redis.ConnectionError:
        print("Failed to connect to Redis.")