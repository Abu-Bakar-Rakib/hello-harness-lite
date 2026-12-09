# Hello Harness Lite

A lightweight Python harness for testing, development, and experimentation.

This repository provides a small dependency-free JSON HTTP server and includes unit tests plus a Harness CI pipeline example.

## Features

- HTTP API with home, health, greeting, and addition endpoints
- Standard-library Python implementation
- Docker support
- Unit tests using `unittest`
- Example Harness CI pipeline

## API endpoints

| Endpoint | Description | Example response |
| --- | --- | --- |
| `GET /` | Application status | `{"message":"Hello from Harness Lite!","status":"ok"}` |
| `GET /health` | Health check | `{"status":"healthy"}` |
| `GET /hello/{name}` | Personalized greeting | `{"message":"Hello, Rakib!"}` |
| `GET /add?a=2&b=3` | Add two integers | `{"a":2,"b":3,"result":5}` |

## Requirements

- Python 3.11 or newer
- Docker (optional)

## Run locally

```bash
python app.py
```

The server listens on `http://localhost:8000`.

### Try it

```bash
curl http://localhost:8000/
curl http://localhost:8000/health
curl http://localhost:8000/hello/Rakib
curl "http://localhost:8000/add?a=2&b=3"
```

## Run tests

```bash
python -m unittest -v
```

The tests start a temporary server on port `8001` and cover the home, health, greeting, and addition endpoints.

## Run with Docker

Build the image:

```bash
docker build -t hello-harness-lite .
```

Run the container:

```bash
docker run --rm -p 8000:8000 hello-harness-lite
```

Then open `http://localhost:8000`.

## Harness pipeline

`harness/pipeline.yml` demonstrates a Harness CI stage that:

1. Uses Python 3.11 Alpine for validation and tests.
2. Compiles `app.py` and `test_app.py`.
3. Runs the unit test suite.
4. Builds and pushes a Docker image.

Before using the pipeline, replace `YOUR_DOCKERHUB_USERNAME/hello-harness-lite` with your Docker Hub repository name and ensure the configured Harness connectors exist.

## Project structure

```text
.
├── app.py                  # JSON HTTP server
├── test_app.py             # unittest test suite
├── Dockerfile              # Python 3.11 container configuration
├── harness/pipeline.yml    # Example Harness CI pipeline
└── .harness/               # Harness configuration
```
