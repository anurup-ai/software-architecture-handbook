# Docker – Containerization and Application Deployment

## 1. Introduction

Have you ever developed an application that works perfectly on your laptop but fails when deployed to another machine?

Some common reasons include:

- Different Python or Java versions.
- Missing dependencies.
- Operating system differences.
- Different environment variables.
- Configuration mismatches.
- Conflicting library versions.

This is commonly described as the **"It works on my machine" problem**.

Docker helps address this problem by packaging an application and its dependencies into a consistent, portable environment.

## 2. What is Docker?

**Docker is a platform used to build, package, distribute, and run applications using containers.**

A container packages an application along with the libraries, dependencies, and runtime configuration it needs.

The same container image can be used across different environments, provided the host supports the required container runtime and architecture.

Docker is widely used in:

- Microservices architecture.
- Cloud-native application development.
- CI/CD pipelines.
- Application deployment.
- AI and ML model serving.
- Development and testing environments.

## 3. Why do we need Docker?

Consider a FastAPI application that requires:

- Python 3.12.
- FastAPI.
- Uvicorn.
- Specific Python dependencies.

Without Docker, developers and deployment environments must independently configure compatible runtime versions and dependencies.

With Docker, you define the application environment using a Dockerfile.

Docker builds an image that can then be used to create containers.

### Without Docker

```text
Developer Machine
    |
    |-- Python 3.12
    |-- FastAPI
    |-- Uvicorn
    |
    v
Application Works

Production Server
    |
    |-- Python 3.10
    |-- Different Dependencies
    |
    v
Application May Fail
```

### With Docker

```text
             Dockerfile
                 |
                 v
           Docker Image
                 |
          +------+------+
          |             |
          v             v
       Container     Container
       Local Dev     Production
          |             |
          v             v
       Consistent packaged environment
```

Docker makes application environments more predictable across development, testing, and deployment.

## 4. Docker Architecture

Docker uses a client-server architecture.

Its important components include:

### 4.1 Docker Client

The Docker Client is the command-line interface used to interact with Docker.

Examples:

```bash
docker build
docker run
docker ps
docker stop
```

The Docker CLI communicates with the Docker Engine.

### 4.2 Docker Engine

Docker Engine is the technology responsible for building and running containers.

Its components include:

- Docker daemon (`dockerd`).
- Docker API.
- Docker CLI.

The daemon manages Docker objects such as images, containers, networks, and volumes.

### 4.3 Docker Image

A Docker image is a read-only template used to create containers.

It contains the application code, runtime, dependencies, and configuration required to start the application.

Example:

```text
fastapi-demo:1.0
```

### 4.4 Docker Container

A container is a running or stopped instance of an image.

You can create multiple containers from the same image.

```text
Image: fastapi-demo:1.0

       |
       +------ Container 1
       |
       +------ Container 2
       |
       +------ Container 3
```

### 4.5 Docker Registry

A Docker Registry stores and distributes Docker images.

Examples:

- Docker Hub.
- GitHub Container Registry.
- Azure Container Registry.
- Amazon Elastic Container Registry.
- Google Artifact Registry.

### 4.6 Docker Volumes

Containers are designed to be replaceable. Their writable container layer is not intended for permanent storage.

Docker Volumes provide persistent storage that can exist independently of a container.

### 4.7 Docker Networks

Docker Networks allow containers to communicate with each other and with external networks, depending on their configuration.

## 5. Important Docker Concepts

| Concept        | Description                                   |
| -------------- | --------------------------------------------- |
| Image          | Template used to create containers            |
| Container      | Running or stopped instance of an image       |
| Dockerfile     | Instructions used to build an image           |
| Registry       | Stores and distributes images                 |
| Volume         | Persistent data storage                       |
| Network        | Enables communication between containers      |
| Docker Engine  | Builds and manages containers                 |
| Docker Compose | Defines and runs multi-container applications |
| Docker Hub     | Public container image registry               |

## 6. Docker vs Virtual Machines

Docker containers and Virtual Machines both provide isolation, but they work differently.

### Virtual Machines

A Virtual Machine runs a complete guest operating system on virtualized hardware.

```text
Physical Infrastructure
          |
       Hypervisor
          |
   +------+------+
   |             |
   v             v
  VM 1          VM 2
   |             |
Guest OS       Guest OS
   |             |
Application    Application
```

### Docker Containers

Containers share the host operating system kernel while maintaining isolated application environments.

```text
Physical Infrastructure
          |
       Host OS
          |
     Container Runtime
          |
   +------+------+
   |             |
   v             v
Container 1    Container 2
   |             |
Application   Application
```

### Comparison

| Feature          | Docker Containers                       | Virtual Machines                                      |
| ---------------- | --------------------------------------- | ----------------------------------------------------- |
| Operating System | Share host kernel                       | Each VM has a guest OS                                |
| Startup          | Generally fast                          | Generally slower                                      |
| Resource usage   | Usually lower                           | Usually higher                                        |
| Isolation        | Process and namespace isolation         | Hardware virtualization                               |
| Portability      | Portable container images               | Portable VM images                                    |
| Best suited for  | Application packaging and microservices | Full OS environments and stronger OS-level separation |

Containers are not a replacement for every VM use case. Both technologies are commonly used together.

## 7. Installing Docker

### macOS

Install Docker Desktop:

https://www.docker.com/products/docker-desktop/

### Windows

Install Docker Desktop:

https://www.docker.com/products/docker-desktop/

Docker Desktop on Windows commonly uses WSL 2 as its Linux container backend.

### Linux

Install Docker Engine using the official installation instructions:

https://docs.docker.com/engine/install/

### Verify Installation

```bash
docker --version
```

Check whether the Docker Engine is running:

```bash
docker info
```

Run a test container:

```bash
docker run hello-world
```

## 8. Hands-on: Build and Run a FastAPI Application

Let's create a simple FastAPI application and run it inside Docker.

### Step 1: Create the Project Structure

```text
02-docker/
│
├── README.md
├── Dockerfile
├── requirements.txt
├── .dockerignore
│
└── app/
    └── main.py
```

### Step 2: Create the FastAPI Application

Create `app/main.py`:

```python
from fastapi import FastAPI

app = FastAPI(
    title="Docker FastAPI Demo",
    version="1.0.0"
)


@app.get("/")
def hello_world():
    return {
        "message": "Hello World!",
        "application": "FastAPI running inside Docker"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
```

### Step 3: Create requirements.txt

```text
fastapi
uvicorn[standard]
```

### Step 4: Create a Dockerfile

```dockerfile
# Select the Python base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app/ ./app/

# Document application port
EXPOSE 8000

# Start the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Understanding the Dockerfile

| Instruction | Purpose                                               |
| ----------- | ----------------------------------------------------- |
| `FROM`      | Selects the base image                                |
| `WORKDIR`   | Sets the working directory                            |
| `COPY`      | Copies files into the image                           |
| `RUN`       | Executes commands while building the image            |
| `EXPOSE`    | Documents the container port                          |
| `CMD`       | Defines the default command when the container starts |

### Step 5: Create .dockerignore

```text
.venv/
__pycache__/
*.pyc
.git/
.env
.pytest_cache/
```

This prevents unnecessary files from being included in the Docker build context.

### Step 6: Build the Docker Image

Open a terminal inside the `02-docker` folder.

Run:

```bash
docker build -t fastapi-hello-world:1.0 .
```

Explanation:

- `docker build`: Builds a Docker image.
- `-t`: Assigns a name and tag.
- `fastapi-hello-world`: Image name.
- `1.0`: Image version.
- `.`: Uses the current directory as the build context.

### Step 7: Verify the Image

```bash
docker images
```

You should find an image named:

```text
fastapi-hello-world
```

### Step 8: Run the Container

```bash
docker run -d -p 8000:8000 --name fastapi-demo fastapi-hello-world:1.0
```

Explanation:

| Argument    | Purpose                                    |
| ----------- | ------------------------------------------ |
| `-d`        | Runs the container in detached mode        |
| `-p`        | Maps a host port to a container port       |
| `8000:8000` | Host port 8000 maps to container port 8000 |
| `--name`    | Assigns a container name                   |

### Step 9: Verify the Running Container

```bash
docker ps
```

This displays running containers.

To view all containers, including stopped ones:

```bash
docker ps -a
```

### Step 10: Test the Application

Open your browser:

```text
http://localhost:8000
```

Expected response:

```json
{
  "message": "Hello World!",
  "application": "FastAPI running inside Docker"
}
```

Health endpoint:

```text
http://localhost:8000/health
```

FastAPI Swagger UI:

```text
http://localhost:8000/docs
```

### Step 11: View Container Logs

```bash
docker logs fastapi-demo
```

Follow logs continuously:

```bash
docker logs -f fastapi-demo
```

### Step 12: Stop the Container

```bash
docker stop fastapi-demo
```

### Step 13: Start the Container Again

```bash
docker start fastapi-demo
```

### Step 14: Remove the Container

```bash
docker stop fastapi-demo
docker rm fastapi-demo
```

### Step 15: Remove the Image

```bash
docker rmi fastapi-hello-world:1.0
```

The image must not be in use by a remaining container.

## 9. Understanding the Complete Docker Flow

The complete workflow can be summarized as:

```text
       Application Source Code
                 |
                 v
             Dockerfile
                 |
                 v
          docker build
                 |
                 v
            Docker Image
                 |
                 v
           docker run
                 |
                 v
          Docker Container
                 |
                 v
          Application Runs
                 |
                 v
         Access through API
```

There are three important distinctions:

- **Dockerfile:** Instructions for building an image.
- **Docker Image:** Packaged application environment.
- **Docker Container:** An instance created from an image.

## 10. Important Docker Commands

### Image Commands

| Command                      | Purpose                 |
| ---------------------------- | ----------------------- |
| `docker images`              | List local images       |
| `docker build -t name:tag .` | Build an image          |
| `docker pull image:tag`      | Download an image       |
| `docker push image:tag`      | Upload an image         |
| `docker rmi image`           | Remove an image         |
| `docker image inspect image` | Inspect image details   |
| `docker image history image` | View image build layers |

### Container Commands

| Command                        | Purpose                         |
| ------------------------------ | ------------------------------- |
| `docker run image`             | Create and start a container    |
| `docker ps`                    | List running containers         |
| `docker ps -a`                 | List all containers             |
| `docker stop container`        | Stop a container                |
| `docker start container`       | Start a stopped container       |
| `docker restart container`     | Restart a container             |
| `docker rm container`          | Remove a container              |
| `docker logs container`        | View container logs             |
| `docker exec -it container sh` | Open a shell inside a container |
| `docker inspect container`     | Inspect container details       |
| `docker stats`                 | View resource usage             |

### Cleanup Commands

```bash
# Remove stopped containers
docker container prune

# Remove unused images
docker image prune

# Remove unused networks
docker network prune

# Remove unused build cache
docker builder prune
```

Use cleanup commands carefully. They may remove resources you intend to reuse.

## 11. Docker Compose

So far, we have run one container.

Real-world applications often consist of multiple services.

For example:

```text
FastAPI Application
       |
       v
    PostgreSQL
       |
       v
      Redis
```

Managing each container separately becomes difficult.

**Docker Compose** allows you to define and run multi-container applications using a YAML configuration file.

### Example docker-compose.yml

```yaml
services:
  api:
    build: .
    container_name: fastapi-api
    ports:
      - "8000:8000"
    depends_on:
      - redis

  redis:
    image: redis:7-alpine
    container_name: fastapi-redis
```

### Start Services

```bash
docker compose up -d
```

### Check Services

```bash
docker compose ps
```

### View Logs

```bash
docker compose logs -f
```

### Stop and Remove Services

```bash
docker compose down
```

Docker Compose is especially useful for local development, integration testing, and running multi-container environments.

## 12. Docker Volumes and Persistent Storage

A container's writable layer is not intended to be permanent storage.

If you remove a container, data stored only in its writable layer is lost.

Docker Volumes solve this problem by providing storage that can survive container replacement.

### Create a Volume

```bash
docker volume create app-data
```

### List Volumes

```bash
docker volume ls
```

### Use a Volume

```bash
docker run -d \
  --name database \
  -v app-data:/var/lib/postgresql/data \
  postgres:17
```

The named volume `app-data` stores database data independently of the container.

For development, bind mounts can also be used to share files between the host and container.

## 13. Docker Networking

Docker networking allows containers to communicate with each other.

Important network types include:

| Network | Description                                                                   |
| ------- | ----------------------------------------------------------------------------- |
| Bridge  | Common network type for containers on one Docker host                         |
| Host    | Container shares the host network namespace                                   |
| None    | Disables normal container networking                                          |
| Overlay | Supports communication across multiple Docker hosts in supported environments |

### Example

Create a custom bridge network:

```bash
docker network create app-network
```

Run a container on the network:

```bash
docker run -d \
  --name redis \
  --network app-network \
  redis:7-alpine
```

Another container connected to the same network can communicate with Redis using its container name as the hostname.

## 14. Docker Image Optimization

Image optimization helps reduce image size, build time, and unnecessary dependencies.

### Use Small Base Images

Prefer suitable slim or minimal images when compatible with your application.

```dockerfile
FROM python:3.12-slim
```

### Use .dockerignore

Exclude unnecessary files such as:

- `.git`
- Virtual environments.
- Cache files.
- Local secrets.
- Test output that is not needed during the build.

### Use Multi-stage Builds

Multi-stage builds allow you to separate build-time dependencies from the final runtime image.

Example:

```dockerfile
FROM python:3.12 AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --prefix=/install -r requirements.txt


FROM python:3.12-slim

WORKDIR /app

COPY --from=builder /install /usr/local

COPY app/ ./app/

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

This is a conceptual example. Validate dependency compatibility and runtime requirements before using it in production.

### Use Layer Caching

Copy dependency files before application source code.

This allows Docker to reuse dependency installation layers when only application source files change.

### Pin Dependency Versions

Avoid relying on unbounded dependency versions in production builds.

Use tested, compatible dependency versions and maintain them deliberately.

## 15. Docker Security Best Practices

- Use trusted base images.
- Avoid running applications as root when possible.
- Do not store passwords or API keys inside Dockerfiles.
- Use environment variables or dedicated secret-management solutions.
- Scan images for known vulnerabilities.
- Keep base images and dependencies updated.
- Use minimal images where practical.
- Avoid exposing unnecessary ports.
- Apply resource limits where appropriate.
- Use read-only filesystems when the application supports them.

Example of creating a non-root user in a Python image:

```dockerfile
RUN useradd --create-home appuser

USER appuser
```

Ensure the application has the necessary file permissions before using this in a real deployment.

## 16. Advanced Docker Topics

After understanding the fundamentals, explore these topics:

| Topic                    | Description                                         |
| ------------------------ | --------------------------------------------------- |
| Multi-stage Builds       | Build optimized images using multiple stages        |
| Docker Compose           | Manage multiple containers                          |
| Volumes and Bind Mounts  | Persist and share data                              |
| Docker Networking        | Configure communication between containers          |
| Image Layers and Caching | Understand image construction and optimize builds   |
| BuildKit                 | Improve image build performance and capabilities    |
| Docker Buildx            | Build images for different platforms                |
| Container Security       | Secure images, runtime, and configurations          |
| Health Checks            | Define application health status                    |
| Resource Limits          | Control CPU and memory consumption                  |
| Private Registries       | Store and distribute private images                 |
| Container Orchestration  | Manage containerized workloads at scale             |
| Kubernetes               | Orchestrate containerized applications              |
| Docker in CI/CD          | Automate image building, testing, and publishing    |
| Docker for AI/ML         | Package model-serving applications and dependencies |

## 17. Docker Alternatives

Docker is a popular container platform, but other tools are available.

| Technology | Purpose                                                                       |
| ---------- | ----------------------------------------------------------------------------- |
| Podman     | Container engine with daemonless architecture and Docker-compatible workflows |
| containerd | Container runtime used by many container platforms                            |
| CRI-O      | Container runtime designed for Kubernetes                                     |
| Buildah    | Build OCI container images                                                    |
| BuildKit   | Build images using an advanced build engine                                   |
| nerdctl    | Docker-compatible CLI for containerd                                          |
| LXC/LXD    | System containers and virtual machine management                              |
| Kubernetes | Container orchestration platform, not a direct replacement for Docker Engine  |

### Docker vs Podman

Podman is one of the common alternatives to Docker Engine.

| Feature             | Docker                      | Podman                                              |
| ------------------- | --------------------------- | --------------------------------------------------- |
| Architecture        | Commonly uses Docker daemon | Daemonless architecture                             |
| CLI                 | Docker CLI                  | Docker-compatible command interface                 |
| Rootless containers | Supported                   | Strong rootless workflow support                    |
| Compose             | Docker Compose              | Supports Compose workflows through compatible tools |
| Image format        | OCI-compatible images       | OCI-compatible images                               |

**Important:** Docker Engine is not the same thing as Docker Desktop. Docker Desktop is a desktop application that bundles tools and services for running a container development environment.

Also, Docker is not the only way to run OCI containers. The container ecosystem includes multiple engines, runtimes, builders, and orchestration platforms.

## 18. Docker in Modern Software Architecture

Docker is commonly used in microservices and cloud-native architectures.

Consider an application with the following services:

```text
                API Gateway
                     |
          +----------+----------+
          |          |          |
          v          v          v
       User       Payment    Notification
      Service     Service      Service
          |          |          |
          +----------+----------+
                     |
                  Database
```

Each service can be packaged as a separate container image.

Benefits include:

- Independent deployment.
- Consistent runtime environments.
- Easier scaling.
- Isolation between services.
- Better integration with CI/CD pipelines.

Containers can run on cloud platforms, virtual machines, developer machines, and Kubernetes clusters.

## 19. Docker in AI and Generative AI

Docker is especially useful when developing AI and Generative AI applications.

An AI application may require:

- Python runtime.
- FastAPI.
- LangChain.
- Model-serving dependencies.
- Database drivers.
- Vector database connectivity.

You can package the API and its dependencies into a Docker image.

A typical AI application architecture:

```text
              Client Application
                      |
                      v
                FastAPI API
                 (Container)
                      |
           +----------+----------+
           |                     |
           v                     v
       LLM Provider          Vector DB
        API / Model           Service
```

Typical use cases:

1. Deploy a RAG application.
2. Package an LLM inference API.
3. Run embedding generation services.
4. Deploy MCP servers.
5. Run multiple AI agents as independent services.
6. Package data-processing applications.

For GPU-based inference, additional host GPU drivers and container runtime configuration may be required. A Docker image alone does not provide GPU hardware access.

## 20. Key Takeaways

- Docker packages applications and their dependencies into container images.
- Images are templates; containers are instances of those images.
- Dockerfiles define how images are built.
- Containers provide consistent application environments.
- Docker Volumes provide persistent storage.
- Docker Networks enable container communication.
- Docker Compose simplifies multi-container applications.
- Multi-stage builds and caching help optimize images.
- Container security is important for production deployments.
- Docker is widely used in microservices, cloud-native systems, and AI applications.

**The most important thing to remember: Docker helps package an application and its runtime environment so that it can be built, distributed, and run consistently across supported environments.**
