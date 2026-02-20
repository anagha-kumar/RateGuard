import time
from fastapi import Request
from redis_client import redis_client

# Load and register Lua script
with open("lua_script.lua", "r") as f:
    lua_script = redis_client.register_script(f.read())

# Configuration
CAPACITY = 10          # Max tokens
REFILL_RATE = 5        # Tokens per second

async def check_rate_limit(request: Request):
    # Identify client by IP
    client_ip = request.client.host
    key = f"rate_limit:{client_ip}"

    current_time = time.time()

    # Call Lua script atomically
    result = lua_script(
        keys=[key],
        args=[CAPACITY, REFILL_RATE, current_time, 1]
    )

    allowed = int(result[0])
    remaining_tokens = float(result[1])

    return allowed == 1, remaining_tokens