# RateGuard

RateGuard is a distributed API rate limiter built using the Token Bucket algorithm with Redis-backed atomic Lua scripting.

It protects backend services from abusive or bursty traffic while ensuring concurrency safety across multiple application instances.

---

##  Problem Statement

In distributed backend systems, multiple application servers may handle requests concurrently.  
Naive in-memory rate limiting fails in such environments because state is not shared across instances.

Additionally, non-atomic updates can introduce race conditions under parallel load, allowing more requests than intended.

RateGuard solves this by:

- Storing rate-limit state in Redis
- Executing refill and token deduction logic atomically using Lua scripting
- Enforcing per-client request quotas with HTTP 429 responses

---

##  Core Design

RateGuard implements the **Token Bucket algorithm**.

Each client is assigned:

- A maximum capacity (bucket size)
- A refill rate (tokens per second)

For every incoming request:

1. Refill tokens based on elapsed time
2. Cap tokens at maximum capacity
3. Deduct one token if available
4. Reject request if no tokens remain

All of this logic executes atomically inside Redis to prevent race conditions.

---

##  Architecture

Client  
↓  
FastAPI Application  
↓  
Rate Limiter Middleware  
↓  
Redis (Atomic Lua Script Execution)  

Redis acts as the shared state store, enabling correctness across multiple app instances.

---

## ⚙️ Configuration (Default)

- Capacity: 10 tokens
- Refill Rate: 5 tokens per second
- Scope: Per client IP
- Expiration: 1 hour TTL per bucket key

---

## 📡 HTTP Behavior

When requests are allowed:

- Status: 200 OK
- Headers:
  - X-RateLimit-Limit
  - X-RateLimit-Remaining

When limit is exceeded:

- Status: 429 Too Many Requests
- Headers:
  - X-RateLimit-Limit
  - X-RateLimit-Remaining
  - Retry-After

---

## 🧪 Stress Testing

Concurrent load testing is implemented using an asynchronous client.

Example output under 20 simultaneous requests:

- 10 requests allowed
- 10 requests rejected (429)

This validates:

- Token bucket correctness
- Atomic concurrency safety
- Distributed state consistency

---

## 🛠 Running Locally

### 1. Start Redis (Docker)
docker run -p 6379:6379 redis


### 2. Install dependencies
pip install -r requirements.txt

### 3. Start the API server
uvicorn app:app --reload

### 4. Test endpoint
http://127.0.0.1:8000/limited


### 5. Run stress test
python stress_test.py

---

## My Learning Outcomes

- Distributed systems fundamentals
- Concurrency control
- Race condition prevention
- Atomic operations in Redis
- API traffic protection patterns
- Middleware-based request interception

---

