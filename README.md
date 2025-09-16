# Movie Server & Client Assignment 🎬

This project provides a containerized Go REST server and a Python client for querying movie data. The server serves movie counts by year, and the client automates the process of fetching this data, handling authentication and pagination.

## Table of Contents

1.  [Features](https://www.google.com/search?q=%23features)
2.  [Prerequisites](https://www.google.com/search?q=%23prerequisites)
3.  [Building and Running the Application](https://www.google.com/search?q=%23building-and-running-the-application)
4.  [API Endpoints](https://www.google.com/search?q=%23api-endpoints)

-----

## Features

  - **Go REST Server**: A simple, containerized REST API that serves movie data.
  - **Python Client**: A command-line client that fetches movie counts for specified years.
  - **Authentication**: The server requires a short-lived token for access, which the client automatically refreshes.
  - **Pagination**: The client handles paginated API responses to ensure all movies for a given year are counted.
  - **Containerization**: Both the server and client are packaged within a single Docker container, simplifying deployment and ensuring a consistent environment.

-----

## Prerequisites

  - **Docker**: Make sure you have Docker installed on your system. Docker is required to build and run the application container. You can download it from the [official Docker website](https://www.docker.com/).
  - **Go**: Go is used for the server.
  - **Python**: Python is used for the client.

-----

## Building and Running the Application

### 1\. Build the Docker Image

First, build the Docker image for the application. This process packages the Go server and the Python client into a single image named `movie-app`.

```bash
docker build -t movie-app .
```

### 2\. Run the Server

Next, run the server in a detached state. This command maps port **8081** on your host machine to port **8080** inside the container, making the server accessible.

```bash
docker run -d -p 8081:8080 --name movie-server movie-app
```

The server will now be running in the background and accessible at `http://localhost:8081`.

### 3\. Run the Client

Once the server is running, you can execute the Python client inside the container to query movie counts. The client takes one or more years as arguments.

```bash
docker exec -it movie-server python client.py 1995 2000
```

#### Example Output:

```yaml
1995: 4155 movies
2000: 4619 movies
```

-----

## API Endpoints

The Go server exposes the following REST API endpoints:

| Endpoint | Description |
| :--- | :--- |
| `POST /api/auth` | Authenticates the client and returns an authorization token. |
| `GET /api/movies/<year>/<page>` | Retrieves a paginated list of movies for a specific year. |
| `GET /api/movies/<year>/count` | (Alternative) Retrieves the total count of movies for a specific year. |
