# Docker Compose Portfolio Application

A multi-container Flask application orchestrated with Docker Compose, integrating Redis for shared application state and service-to-service communication through Docker's internal network.

This project demonstrates containerization, multi-service orchestration, Docker networking, application health monitoring, and practical container security hardening.

## Project Overview

This project implements a multi-service application architecture using Flask, Redis, and Docker Compose.

The Flask application provides a web interface and maintains a shared visit counter using Redis as its data store. Docker Compose manages both services, their lifecycle, network connectivity, health monitoring, and application startup.

The application communicates with Redis through the Compose service name rather than a hardcoded container IP address, allowing service discovery through Docker's internal DNS.

The project also includes security controls designed to reduce container privileges, restrict unnecessary filesystem access, and limit network exposure.

## Problem Statement

Applications that depend on separate data services require reliable service connectivity, consistent runtime configuration, and coordinated startup and shutdown operations.

Managing individual containers manually introduces unnecessary operational overhead and makes service discovery and local environment configuration more difficult to maintain.

Containerized applications also require appropriate security controls to reduce unnecessary privileges, restrict resource access, and improve service reliability.

## Solution

Implemented a multi-container architecture using Docker Compose to coordinate the Flask application and Redis service.

The implementation provides:

- **Application containerization:** Packages the Flask application and its Python dependencies into a dedicated Docker container.
- **Service orchestration:** Uses Docker Compose to manage application and Redis services through a single configuration.
- **Internal service discovery:** Connects Flask to Redis using the Compose service name `redis`.
- **Shared application state:** Stores and increments the website visit counter in Redis.
- **Network configuration:** Uses Docker Compose's internal network for service-to-service communication.
- **Port mapping:** Exposes the Flask application through host port `5001`, mapped to container port `5000`.
- **Operational management:** Supports service startup, shutdown, inspection, logging, and troubleshooting through Docker Compose commands.
- **Container security:** Runs Flask as a non-root user and restricts container privileges.
- **Health monitoring:** Implements application and Redis health checks.
- **Filesystem protection:** Configures a read-only root filesystem for the web container.
- **Network exposure restriction:** Binds the application to localhost instead of all host interfaces.

## Architecture

### Application Architecture

```mermaid
flowchart LR
    Browser[Web Browser] -->|localhost:5001| Web[Flask Application]
    Web -->|Redis service name: redis| Redis[(Redis 7 Alpine)]
    Compose[Docker Compose] -. manages .-> Web
    Compose -. manages .-> Redis
```

### Service Responsibilities

| Component | Responsibility |
|---|---|
| Flask | Handles HTTP requests and application interface |
| Redis | Stores the shared website visit counter |
| Docker | Packages and runs application containers |
| Docker Compose | Coordinates services, networking, and lifecycle |
| Docker Internal DNS | Resolves the Redis service name |
| Health Checks | Monitor application and Redis availability |

### Network and Port Configuration

| Configuration | Value |
|---|---|
| Application service | `web` |
| Redis service | `redis` |
| Flask container port | `5000` |
| Host application port | `5001` |
| Host binding | `127.0.0.1` |
| Redis service port | `6379` |
| Application Redis hostname | `redis` |
| Redis host port publishing | Not configured |

The Flask application connects to Redis using the hostname `redis` and the Redis service's internal port.

The browser accesses Flask through:

`http://localhost:5001`

Redis is not published directly to the host and is accessed through the internal Docker Compose network.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application runtime |
| Flask | Web application framework |
| Redis 7 Alpine | In-memory data store |
| Redis Python Client | Application-to-Redis communication |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |
| Linux Container Security | Privilege and access restrictions |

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
- Non-root application container execution.
- Read-only container root filesystem.
- Linux capability restrictions.
- Privilege escalation protection.
- Application and Redis health checks.
- Restart policies for improved service reliability.
- Redis connection timeout configuration.
- Localhost-only application exposure.

## Docker Security Hardening

### 1. Non-Root Container Execution

The Flask application runs as a dedicated non-root user with UID `10001`.

This reduces the impact of a potential application compromise by limiting privileges inside the container.

The Docker image creates the application user and assigns ownership of the application file.

### 2. Read-Only Root Filesystem

The web container uses a read-only root filesystem.

This helps prevent unauthorized filesystem modifications during runtime.

A temporary filesystem is mounted at `/tmp` for temporary application data.

### 3. Linux Capability Restrictions

The web container drops all Linux capabilities:

```yaml
cap_drop:
  - ALL
```

This minimizes unnecessary privileges available to the application.

### 4. Privilege Escalation Protection

The container uses:

```yaml
security_opt:
  - no-new-privileges:true
```

This prevents processes inside the container from gaining additional privileges through privilege escalation mechanisms.

### 5. Network Exposure Restriction

The Flask application is exposed through:

```yaml
ports:
  - "127.0.0.1:5001:5000"
```

This restricts host-side access to localhost rather than exposing the application directly on all network interfaces.

Redis is not published on a host port and remains accessible through the internal Docker Compose network.

### 6. Health Monitoring

The project includes health checks for both Flask and Redis.

The Flask health endpoint:

`/health`

checks Redis connectivity and returns a healthy or unhealthy response.

Redis uses its native `redis-cli ping` command for health monitoring.

The web service is configured to wait for Redis to become healthy before starting.

### 7. Reliability Improvements

- Container restart policies are configured.
- Flask waits for Redis health before starting.
- Redis connection timeouts are configured.
- Application-level Redis error handling is implemented.
- The application returns HTTP 503 when Redis remains unavailable.
- Docker Compose health checks monitor service availability.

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
- Health checks.
- Service startup and shutdown.
- Container restart policies.

### 4. Shared State Management

Implemented a visit counter backed by Redis.

Each application visit increments the counter stored under the Redis key `visits`.

This allows the application to maintain shared counter state outside the Flask container's local process memory.

### 5. Container Security Configuration

Applied container security hardening through:

- Dedicated non-root application user.
- Read-only root filesystem.
- Dropped Linux capabilities.
- No-new-privileges configuration.
- Localhost-only port binding.
- Internal Redis networking.

### 6. Operational Validation

Verified the deployment through:

- Docker Compose service inspection.
- Application access through the mapped host port.
- Redis connectivity testing.
- Redis counter inspection.
- Application health endpoint testing.
- Container logs and service status.
- Non-root user verification.
- Docker container security configuration inspection.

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
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── docs/
│   └── screenshots/
│       ├── docker-compose-app.png
│       ├── docker-compose-services.png
│       └── redis-counter.png
│
├── compose.yaml
├── README.md
└── .gitignore
```

## Requirements

- Docker Desktop
- Docker Compose
- Git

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

### 7. Test Application Health

```bash
curl http://localhost:5001/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

### 8. Verify Non-Root Execution

```bash
docker compose exec web id
```

Expected output should show UID `10001` and the application user.

### 9. Verify Container Security Controls

```bash
docker inspect "$(docker compose ps -q web)" \
  --format 'ReadonlyRootfs={{.HostConfig.ReadonlyRootfs}} CapDrop={{.HostConfig.CapDrop}} SecurityOpt={{.HostConfig.SecurityOpt}}'
```

Expected security settings:

- `ReadonlyRootfs=true`
- `CapDrop=[ALL]`
- `no-new-privileges:true`

### 10. Stop Services

```bash
docker compose stop
```

### 11. Restart Services

```bash
docker compose start
```

### 12. Remove Containers and Network

```bash
docker compose down
```

## Validation Results

The security-hardened deployment was tested successfully.

| Validation | Result |
|---|---|
| Docker Compose configuration | Validated |
| Docker image build | Successful |
| Flask application response | Successful |
| Redis health check | Healthy |
| Flask health endpoint | Healthy |
| Non-root container execution | Verified |
| Read-only root filesystem | Enabled |
| Linux capabilities | Dropped |
| No-new-privileges | Enabled |
| Redis host port exposure | Not configured |
| Application host binding | Localhost only |
| Docker Compose service health | Healthy |

## Operational Considerations and Limitations

- **Redis persistence:** Persistent storage is not currently configured. Redis data may be lost when the Redis container is removed or recreated.
- **Application server:** The Flask development server is intended for local execution and is not configured as a production-grade WSGI deployment.
- **Automated testing:** An automated test suite is not currently included.
- **External access:** The application is exposed through the configured localhost port. Public cloud deployment is not part of this implementation.
- **Redis authentication:** Redis authentication and TLS are not currently configured. The service is restricted to the internal Compose network.
- **Image pinning:** Container images use version tags rather than immutable image digests.

## Potential Engineering Enhancements

- Configure Redis persistent storage using Docker volumes.
- Introduce a production WSGI server such as Gunicorn.
- Add automated application and integration tests.
- Add container vulnerability scanning.
- Pin container images to immutable digests.
- Implement environment-based configuration and secret management.
- Introduce CI validation through GitHub Actions.
- Add structured logging and application monitoring.
- Configure CPU and memory resource limits.
- Introduce Redis authentication and TLS where appropriate.

## Project Outcome

The implementation demonstrates a coordinated multi-container application architecture in which Docker Compose manages the Flask application and Redis service.

It establishes service-to-service communication through Docker's internal DNS, maintains shared application state using Redis, and provides centralized operational controls for managing and validating the application environment.

The security hardening improvements demonstrate practical knowledge of container privilege restriction, filesystem protection, network exposure management, health monitoring, and deployment reliability.

This project serves as a portfolio demonstration of DevOps, containerization, cloud infrastructure, and Docker security engineering skills.

## Author

**Umar Arshad**

[GitHub Profile](https://github.com/umararshad0) · [Project Repository](https://github.com/umararshad0/docker-compose-portfolio)
