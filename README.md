# Docker Compose Portfolio App

A small Flask and Redis application orchestrated as a multi-service Docker Compose project.

## Problem & Solution

- **Problem:** An application that stores state in a separate service needs reliable service discovery and local startup steps.
- **Approach:** Compose starts the Flask web service and Redis, and the app uses the Compose service name to reach Redis.
- **Outcome:** The demo makes container networking and a shared visit counter easy to explore locally.

## Screenshots

<table>
  <tr>
    <td align="center" valign="top">
      <img src="docs/screenshots/docker-compose-app.png" alt="Docker Compose web application" width="420">
      <br><sub>Docker Compose web application</sub>
    </td>
    <td align="center" valign="top">
      <img src="docs/screenshots/docker-compose-services.png" alt="Docker Compose services" width="420">
      <br><sub>Docker Compose services</sub>
    </td>
  </tr>
  <tr>
    <td align="center" valign="top">
      <img src="docs/screenshots/redis-counter.png" alt="Redis counter verification" width="420">
      <br><sub>Redis counter verification</sub>
    </td>
    <td></td>
  </tr>
</table>

## Architecture Diagram

```mermaid
flowchart LR
    Browser -->|localhost:5001| Web[Flask web service]
    Web -->|service name: redis| Redis[(Redis 7)]
    Compose[Docker Compose] -. manages .-> Web
    Compose -. manages .-> Redis
```

### Architecture Notes

- **Web:** Python 3.12, Flask, and the Redis Python client.
- **Database/cache:** Redis 7 Alpine.
- **Container orchestration:** Docker Compose.
- **Port mapping:** Host port `5001` maps to container port `5000`.

## Project Details

### Overview


The application displays a web page and tracks the number of visits using Redis. Docker Compose manages the web application and Redis services and connects them through its default network.


### Features


- Runs the Flask web app in a Docker container.
- Runs Redis as a separate service.
- Uses the Compose service name `redis` for service-to-service communication.
- Increments a visit counter stored in Redis.
- Supports building, starting, stopping, restarting, and inspecting services using Docker Compose.


### Requirements


- Docker Desktop
- Docker Compose


### Run the project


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


### Current limitations


- Redis data is not yet configured with persistent storage, so the counter may be lost when the Redis container is removed or recreated.
- The Flask development server is intended for local learning, not production deployment.
- The application currently has no automated test suite.


### Learning outcomes


This project demonstrates basic containerization, multi-service orchestration, port mapping, container networking, service troubleshooting, and Redis integration.

## Author

**Umar Arshad** · [GitHub](https://github.com/umararshad0)
