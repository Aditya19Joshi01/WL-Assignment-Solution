# Stage 1: Build Go server
FROM golang:1.24.6-alpine AS builder

WORKDIR /app
COPY . .

# Fix missing version by creating version.go
RUN printf 'package main\n\nconst version = "1.0.0"\n' > version.go

# Build server binary
RUN go build -o movie-server .

# Stage 2: Runtime with Python
FROM python:3.11-slim

WORKDIR /app

# Copy server binary
COPY --from=builder /app/movie-server /app/movie-server

# Copy Python client
COPY client.py /app/client.py

# Install requests library
RUN pip install requests

EXPOSE 8080
CMD ["./movie-server"]
