# Lab 09 — M1 Docker Warm-up (D1–D4)

**Owner:** M1 (`vinhdu1233-tech`) · **Issue:** [#85](https://github.com/vinhdu1233-tech/assistant-core-team05/issues/85) · **Tag:** `hello-api:1.0`.

This folder reproduces the **official CSC10014 Lab 09 `practice/hello-docker` starter**. The instructor's `requirements.txt` and `.dockerignore` are retained unchanged; `hello_api.py` is behavior-identical to the official file with only one blank line added after the module docstring for repository-wide Ruff formatting. Only the four Dockerfile TODO requirements D1–D4 are filled in, preserving the original order and caching intent. Do not confuse this warm-up with M2's production API `Dockerfile`.

## D1–D4 checklist

| Requirement | Implementation |
| --- | --- |
| D1 small Python base | `FROM python:3.12-slim` |
| D2 dependency layer caching | `WORKDIR /app`, `COPY requirements.txt .`, `RUN pip install --no-cache-dir -r requirements.txt` |
| D3 application code | `COPY hello_api.py .` |
| D4 container entrypoint | `EXPOSE 8000`, `CMD ["uvicorn", "hello_api:app", "--host", "0.0.0.0", "--port", "8000"]` |

## Commands to run locally

From repository root:

```bash
cd lab09/practice/hello-docker
docker build -t hello-api:1.0 .
docker run --rm --name lab09-m1-hello -p 8000:8000 hello-api:1.0
```

From **another** terminal while the container is running:

```bash
curl -i http://localhost:8000/hello/Lan
```

Expected HTTP 200 and JSON body:

```json
{"message":"Hello, Lan!"}
```

Also check `http://localhost:8000/docs`. Stop with Ctrl+C, or `docker stop lab09-m1-hello` in a separate terminal.

To avoid a conflict if port 8000 is already used, change **only the host port**: `docker run --rm -p 8001:8000 hello-api:1.0`, then open `http://localhost:8001/hello/Lan`. The container still listens on port 8000.

## Automated evidence — GitHub Actions

The M1 workflow `.github/workflows/lab09-m1-hello-docker.yml` runs on the actual Linux Docker daemon of a hosted GitHub Actions runner and verifies:

1. `docker build -t hello-api:1.0 .` completes successfully.
2. The new image exists as `hello-api:1.0`.
3. `docker run --rm -d -p 127.0.0.1:8000:8000 hello-api:1.0` starts a live server.
4. `curl` connects to `/hello/Lan`, returns **HTTP 200** and the exact JSON `{"message":"Hello, Lan!"}`. The API docs and root endpoint also respond.
5. The container image, running container and server logs are captured; container is stopped at the end.
6. A headless browser captures the **actual live HTTP endpoint screenshot**, plus a separate visual capture of the genuine Docker build / run logs. Both PNG files, raw logs and HTTP response are uploaded as a GitHub Actions artifact `lab09-m1-hello-docker-evidence`.

The log screenshot is a **browser rendering of captured CI terminal output**, clearly labeled as such; it is not passed off as a photograph of a local machine. The endpoint screenshot is a browser capture of the running container's actual URL. The GitHub Actions log and downloadable artifact are the source of evidence. If images are unavailable, the workflow must fail rather than silently claim it produced screenshots.

Test the starter Python API and Dockerfile contract with:

```bash
python -m pytest -q tests/test_lab09_m1_hello_docker.py
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
```

**Environment note:** the AI working container does not have a Docker CLI. Build, run, and screenshots are verified on GitHub-hosted CI, not represented as local Docker execution.

**Security:** synthetic student name `Lan`, no `.env`, secrets, API keys or SQLite data committed. The official `.dockerignore` prevents `.env` and virtual environment from entering the warm-up image.

**Lab 09 team boundary:** M2 owns the production API Dockerfile, M4 owns Compose/UI, M5 owns main Docker CI, M3 owns integration/release. This PR does not change any teammate's files or tag `v0.9-deploy`.
