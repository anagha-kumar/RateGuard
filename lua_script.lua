local key = KEYS[1]

local capacity = tonumber(ARGV[1])
local refill_rate = tonumber(ARGV[2])
local current_time = tonumber(ARGV[3])
local requested = tonumber(ARGV[4])

-- Fetch existing token data
local data = redis.call("HMGET", key, "tokens", "timestamp")

local tokens = tonumber(data[1])
local last_time = tonumber(data[2])

-- Initialize bucket if it doesn't exist
if tokens == nil then
    tokens = capacity
    last_time = current_time
end

-- Calculate elapsed time
local delta = math.max(0, current_time - last_time)

-- Refill tokens
local refill = delta * refill_rate
tokens = math.min(capacity, tokens + refill)

-- Check if enough tokens are available
if tokens < requested then
    return {0, tokens}
end

-- Deduct requested tokens
tokens = tokens - requested

-- Save updated state
redis.call("HMSET", key, "tokens", tokens, "timestamp", current_time)
redis.call("EXPIRE", key, 3600)

return {1, tokens}