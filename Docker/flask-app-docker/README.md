# flask-app-docker

A tiny Flask web app packaged as a Docker image. It is my first Docker project (Week 1, Day 6 of my DevOps learning plan). The same image will later be pushed to a registry from a GitLab CI pipeline (Week 2) and deployed on AWS ECS (Week 6).

## What this project does

- Runs a small web server with two URLs:
  - `/` returns `Hello from Flask in Docker`
  - `/health` returns `{"status":"ok"}` (the kind of health-check URL load balancers and Kubernetes use)
- Packages the app, Python 3.12 and Flask into one image so it runs the same on any machine.

## Files

| File | Purpose |
|---|---|
| `app.py` | The Flask app. Listens on port 5000 with `host="0.0.0.0"` so it accepts connections from outside the container |
| `requirements.txt` | Python packages to install (just `flask`) |
| `Dockerfile` | The recipe used to build the image |
| `.dockerignore` | Files kept out of the build (optional but recommended): `venv/`, `__pycache__/`, `.git`, `*.log` |

### Dockerfile, line by line

| Line | Meaning |
|---|---|
| `FROM python:3.12-slim` | Start from a small image that already has Python 3.12 |
| `WORKDIR /app` | Create `/app` in the image and work from there |
| `COPY requirements.txt .` | Copy the dependency list in first (so Docker can cache the install step) |
| `RUN pip install --no-cache-dir -r requirements.txt` | Install Flask at build time. `--no-cache-dir` keeps the image smaller |
| `COPY app.py .` | Copy the code in |
| `EXPOSE 5000` | Documentation only: the app listens on 5000. It does not publish the port |
| `CMD ["python", "app.py"]` | The command that runs when a container starts (not during the build) |

Order matters: dependencies are copied and installed before the code, so changing `app.py` does not reinstall Flask.

## Build

```bash
docker build -t flask-app:1.0 .
```

- `-t flask-app:1.0` names the image `flask-app` and tags it version `1.0`
- `.` is the build context (the current folder)

Expected: `FINISHED`, and the image named `docker.io/library/flask-app:1.0`.

**My first build took about 617 seconds.** Almost all of it (586 s) was the one-time download of the `python:3.12-slim` base image from Docker Hub over a slow connection (about 50 KB/s). `pip install` took 8 s, so PyPI was fine. The image is now cached locally, so rebuilds take seconds.

## Run

```bash
docker run -d -p 8080:5000 --name web flask-app:1.0
```

| Part | Meaning |
|---|---|
| `-d` | Run in the background (detached) |
| `-p 8080:5000` | Map my machine's port 8080 to the container's port 5000 (host:container) |
| `--name web` | Name the container `web` (names must be unique) |
| `flask-app:1.0` | The image to start |

Expected: a long container ID is printed.

## Test

```bash
curl http://localhost:8080
curl http://localhost:8080/health
```

Expected output:

```
Hello from Flask in Docker
{"status":"ok"}
```

## Inspect

| Command | Purpose | What to expect |
|---|---|---|
| `docker ps` | List running containers | `web`, status `Up`, ports `0.0.0.0:8080->5000/tcp` |
| `docker ps -a` | List all containers, including stopped ones | Useful when a container exits immediately |
| `docker logs web` | Show what the app printed | Flask startup lines, a "development server" warning (normal), and one line per request, e.g. `GET / ... 200` |
| `docker exec -it web sh` | Open a shell inside the running container | `pwd` is `/app`, `ls` shows `app.py requirements.txt`. Type `exit` to leave (the container keeps running). In Git Bash use `winpty docker exec -it web sh` |
| `docker images` | List local images | `flask-app 1.0` and `python 3.12-slim` |

## Stop and clean up

```bash
docker stop web      # polite shutdown (SIGTERM, then SIGKILL after 10 s)
docker rm web        # delete the stopped container
docker images        # the image is still there
```

If `docker rm` is skipped, running `--name web` again fails with "container name already in use".

## Break it on purpose

### Failure 1: wrong file in `CMD`

Change the last line of the Dockerfile to `CMD ["python", "nope.py"]`, rebuild, and run.

$ docker logs web
python: can't open file '/app/nope.py': [Errno 2] No such file or directory

- Expected: the container starts and exits immediately. `docker ps -a` shows `Exited (2)`. `docker logs web` shows Python cannot open `nope.py`. Exit code 2 is Python reporting a missing file.
- What I saw: Exited (2) 33 seconds ago, Exited (2), python: can't open file '/app/nope.py': [Errno 2] No such file or directory

- How I debugged it: docker ps -a and docker logs web
- Fix: restore `CMD ["python", "app.py"]`, rebuild, run again.

### Failure 2: wrong port mapping

Run with `-p 8080:5001`.

- Expected: the container is `Up`, but `curl http://localhost:8080` fails, because nothing listens on 5001 inside the container.
- What I saw: $ curl http://localhost:8080
curl: (52) Empty reply from server

stop the old container & remove it & correct the port & run the conatiner with the aligned port

- Fix: map to the port the app really uses, `-p 8080:5000`.

## Troubleshooting notes

- **Container exits immediately:** run `docker ps -a` (status and exit code), then `docker logs <name>`. Run it with `-it` and a shell to explore. Check `CMD`/`ENTRYPOINT`, missing files, and missing environment variables.
- **Port not reachable:** check `docker ps` for the port mapping, and confirm the app listens on `0.0.0.0` (not `127.0.0.1`) and on the port in the mapping.
- **Slow first build:** the base image download. Check the network, VPN or proxy.
- **Permission denied on the Docker socket (Linux/WSL):** add the user to the `docker` group (`sudo usermod -aG docker $USER`), then log out and restart WSL (`wsl --shutdown` from PowerShell).

## Concepts

- **Image vs container:** an image is a read-only template (the recipe). A container is a running instance of it. Many containers can start from one image.
- **Layers and cache:** each Dockerfile instruction creates a layer. Docker reuses unchanged layers, which is why instruction order matters.
- **Registry:** images are stored in registries such as Docker Hub. `FROM` pulls from one.
- **Tags:** `1.0` is a version label. Avoid depending on `latest`, because it can change.
- **`EXPOSE` vs `-p`:** `EXPOSE` documents the port, `-p` actually publishes it.
- **`CMD` vs `ENTRYPOINT`:** `ENTRYPOINT` is the fixed executable, `CMD` supplies default arguments that can be overridden. `RUN` happens at build time, `CMD` at container start.
- **`COPY` vs `ADD`:** use `COPY` for plain files. `ADD` can also unpack archives and fetch URLs, which is rarely needed.
- **Secrets:** never put secrets in an image. Anyone with the image can read them.
- **Development server warning:** Flask's built-in server is for development. Production would use a server such as gunicorn.

## What I learned / next steps

- Next (Day 7): multi-stage build, non-root user, `.dockerignore`, `HEALTHCHECK`, and `docker compose` with a second service.
- Later: push the image to a registry from GitLab CI (Week 2) and run it on ECS Fargate (Week 6).
