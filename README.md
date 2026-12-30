# Love Calculator

It is a simple Flask application that calculates a love score between two names and stores recent calculations in Redis.

## Docker Hub Repository
https://hub.docker.com/r/kike33/love-calculator

## What my application does
- Accepts two names via a web form
- Computes a deterministic love score
- Stores the last 10 calculations in Redis
- Displays recent calculations from Redis

## How to build and run

```bash
docker compose up --build -d

## How my Docker volume works

The love-data named volume is mounted at /data in the Redis container. Redis writes its persistence files there, so data survives docker compose down and container rebuilds. Only docker compose down -v removes the volume and data.

## How my containers communicate

Both services are attached to a user-defined bridge network called love-net. The web service connects to Redis using the service name cache as the hostname on port 6379 (REDIS_HOST=cache). Docker's embedded DNS resolves cache to the Redis container's IP address.

## How to start the application using Docker Compose. 

docker compose up --build -d
docker compose ps

## To stop:

docker compose down
