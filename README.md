# Docker Compose Portfolio Application

A multi-container Flask application orchestrated with Docker Compose, integrating Redis for shared application state and service-to-service communication through Docker's internal network.

## Project Overview

This project implements a multi-service application architecture using Flask, Redis, and Docker Compose.

The Flask application provides a web interface and maintains a shared visit counter using Redis as its data store. Docker Compose manages both services, their lifecycle, network connectivity, and application startup.

The application communicates with Redis through the Compose service name rather than a hardcoded container IP address, allowing service discovery through Docker's internal DNS.

## Problem Statement

Applications that depend on separate data services require reliable service connectivity, consistent runtime configuration, and coordinated startup and shutdown operations.

Managing individual containers manually introduces unnecessary operational overhead and makes service discovery and local environment configuration more difficult to maintain.

## Solution

Implemented a multi-container architecture using Docker Compose to coordinate the Flask application and Redis service.

The implementation provides:

- **Application containerization:** Packages the Flask application and its Python dependencies into a dedicated Docker container.
- **Service orchestration:** Uses Docker Compose to manage application and Redis services through a single configuration.
- **Internal service discovery:** Connects Flask to Redis using the Compose service name `redis`.
- **Shared application state:** Stores and increments the website visit counter in Redis.
- **Network configuration:** Uses Docker Compose's default network for internal service communication.
- **Port mapping:** Exposes the Flask application through host port `5001`, mapped to container port `5000`.
- **Operational management:** Supports service startup, shutdown, inspection, logging, and troubleshooting through Docker Compose commands.

## Architecture

### Application Architecture

```mermaid
flowchart LR
    Browser[Web Browser] -->|localhost:5001| Web[Flask Application]
    Web -->|Redis service name: redis| Redis[(Redis 7)]
    Compose[Docker Compose] -. manages .-> Web
    Compose -. manages .-> Redis
```

### Service Responsibilities

| Component | Responsibility |
|---|---|
| Flask | Handles HTTP requests and renders the application interface |
| Redis | Stores the shared website visit counter |
| Docker | Packages and runs application containers |
| Docker Compose | Coordinates services, networking, and lifecycle |
| Docker Internal DNS | Resolves the Redis service name |

### Network and Port Configuration

| Configuration | Value |
|---|---|
| Application service | `web` |
| Redis service | `redis` |
| Flask container port | `5000` |
| Host application port | `5001` |
| Redis service port | `6379` |
| Application Redis hostname | `redis` |

The Flask application connects to Redis using the hostname `redis` and the Redis service's internal port. The browser accesses Flask through `http://localhost:5001`.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application runtime |
| Flask | Web application framework |
| Redis 7 Alpine | In-memory data store |
| Redis Python Client | Application-to-Redis communication |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |

## Key Features

- Flask application running in an isolated Docker container.
- Redis running as a separate service.
- Compose-managed service lifecycle.
- Internal service discovery using Docker DNS.
- Shared visit counter stored in Redis.
- Host-to-container port mapping.
- Centralized service logs.
- Redis connectivity and data verification.
- Independent service management through Docker Compose.

## Implementation Methodology

### 1. Application Configuration

Configured the Flask application using Python 3.12 and the Flask framework.

The application handles incoming web requests and communicates with Redis through the Redis Python client.

### 2. Redis Integration

Configured Redis 7 Alpine as a separate service.

The application uses the Redis service hostname rather than a static IP address, allowing Docker Compose to resolve the service through its internal network.

### 3. Multi-Service Orchestration

Defined the Flask and Redis services in the Docker Compose configuration.

Compose manages:

- Service definitions.
- Container creation.
- Application port mapping.
- Internal networking.
- Service startup and shutdown.

### 4. Shared State Management

Implemented a visit counter backed by Redis.

Each application visit increments the counter stored under the Redis key `visits`.

This allows the application to maintain shared counter state outside the Flask container's local process memory.

### 5. Operational Validation

Verified the deployment through:

- Docker Compose service inspection.
- Application access through the mapped host port.
- Redis connectivity testing.
- Redis counter inspection.
- Container logs and service status.

## Screenshots and Implementation Evidence

The following screenshots demonstrate the running application, Docker Compose services, and Redis counter verification.

### Application Interface

![Docker Compose web application](docs/screenshots/docker-compose-app.png)

### Docker Compose Services

![Docker Compose services](docs/screenshots/docker-compose-services.png)

### Redis Counter Verification

![Redis counter verification](docs/screenshots/redis-counter.png)

## Repository Structure

```text
docker-compose-portfolio/
│
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
│
└── docs/
    └── screenshots/
        ├── docker-compose-app.png
        ├── docker-compose-services.png
        └── redis-counter.png
```

*The structure above reflects the expected project layout. Adjust filenames if the actual repository uses different names.*

## Requirements

- Docker Desktop
- Docker Compose

## Deployment and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/umararshad0/docker-compose-portfolio.git
```

```bash
cd docker-compose-portfolio
```

### 2. Build and Start Services

```bash
docker compose up --build -d
```

This builds the application image and starts the Flask and Redis services in detached mode.

### 3. Access the Application

Open:

```text
http://localhost:5001
```

### 4. Inspect Service Status

```bash
docker compose ps
```

### 5. Review Service Logs

```bash
docker compose logs
```

To inspect only the Flask application:

```bash
docker compose logs web
```

To inspect Redis:

```bash
docker compose logs redis
```

### 6. Verify Redis Connectivity

Test the Redis service:

```bash
docker compose exec redis redis-cli PING
```

Expected response:

```text
PONG
```

Inspect the application visit counter:

```bash
docker compose exec redis redis-cli GET visits
```

### 7. Stop Services

```bash
docker compose stop
```

### 8. Restart Services

```bash
docker compose start
```

### 9. Remove Containers and Network

```bash
docker compose down
```

## Operational Considerations and Limitations

- **Redis persistence:** Persistent storage is not currently configured. Redis data may be lost when the Redis container is removed or recreated.
- **Application server:** The Flask development server is intended for local execution and is not configured as a production-grade WSGI deployment.
- **Automated testing:** An automated test suite is not currently included.
- **External access:** The application is exposed through the configured local host port; public cloud deployment is not part of this implementation.

## Potential Engineering Enhancements

- Configure Redis persistent storage using Docker volumes.
- Introduce a production WSGI server such as Gunicorn.
- Add application and service health checks.
- Implement automated application and integration tests.
- Add environment-based configuration and secret management.
- Introduce CI validation through GitHub Actions.
- Add structured logging and application monitoring.

## Health Check Configuration Update

The Flask health check in `compose.yaml` has been consolidated into a compact list-form command.

Existing health check settings are preserved:
- Interval: 30 seconds
- Timeout: 5 seconds
- Retries: 3

Validation:
- Docker Compose configuration syntax checked.
- Flask `/health` endpoint verified using curl.

## Project Outcome

The implementation demonstrates a coordinated multi-container application architecture in which Docker Compose manages the Flask application and Redis service.

It establishes service-to-service communication through Docker's internal DNS, maintains shared application state using Redis, and provides centralized operational controls for managing and validating the application environment.

## Author

**Umar Arshad**

[GitHub Profile](https://github.com/umararshad0) · [Project Repository](https://github.com/umararshad0/docker-compose-portfolio)
