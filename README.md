# Docker Compose Portfolio App

A small multi-container application built to practise Docker, Docker Compose, Python Flask, and Redis.

## Overview

The application displays a web page and tracks the number of visits using Redis. Docker Compose manages the web application and Redis services and connects them through its default network.

## Architecture

- **Web:** Python 3.12, Flask, and the Redis Python client.
- **Database/cache:** Redis 7 Alpine.
- **Container orchestration:** Docker Compose.
- **Port mapping:** Host port `5001` maps to container port `5000`.

## Features

- Runs the Flask web app in a Docker container.
- Runs Redis as a separate service.
- Uses the Compose service name `redis` for service-to-service communication.
- Increments a visit counter stored in Redis.
- Supports building, starting, stopping, restarting, and inspecting services using Docker Compose.

## Requirements

- Docker Desktop
- Docker Compose

## Run the project

Clone the repository and enter the project directory:

```bash
git clone https://github.com/umararshad0/docker-compose-portfolio.git
cd docker-compose-portfolio
```

Build and start the services:

```bash
docker compose up --build -d
```

Open the application at:

http://localhost:5001

Check service status and logs:

```bash
docker compose ps
docker compose logs
```

Test Redis:

```bash
docker compose exec redis redis-cli PING
docker compose exec redis redis-cli GET visits
```

Stop the services:

```bash
docker compose stop
```

Restart the services:

```bash
docker compose start
```

Remove the containers and Compose network:

```bash
docker compose down
```

## Screenshots

### Web Application

The Flask web app displays the visit counter stored in Redis.

![Docker Compose web application](docs/screenshots/docker-compose-app.png)

### Running Services

Both the web application and Redis containers running through Docker Compose.

![Docker Compose services](docs/screenshots/docker-compose-services.png)

### Redis Counter

Redis responds to a health check and stores the application's visit count.

![Redis counter verification](docs/screenshots/redis-counter.png)

## Current limitations

- Redis data is not yet configured with persistent storage, so the counter may be lost when the Redis container is removed or recreated.
- The Flask development server is intended for local learning, not production deployment.
- The application currently has no automated test suite.

## Learning outcomes

This project demonstrates basic containerization, multi-service orchestration, port mapping, container networking, service troubleshooting, and Redis integration.

