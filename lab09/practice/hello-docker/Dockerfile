# Lab 9 warm-up: package the Lab 4 hello API as a container image.
# Completed D1–D4 from the official CSC10014 Lab 09 starter.
# Run from this folder:
#   docker build -t hello-api:1.0 .
#   docker run --rm -p 8000:8000 hello-api:1.0
#   open http://localhost:8000/hello/Lan

# D1: start from an official, small Python image
FROM python:3.12-slim

WORKDIR /app

# D2: copy the dependency list and install it (cache unaffected by code-only edits)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# D3: copy the actual official hello API, not the entire repository
COPY hello_api.py .

EXPOSE 8000

# D4: bind the application to all container interfaces
CMD ["uvicorn", "hello_api:app", "--host", "0.0.0.0", "--port", "8000"]
