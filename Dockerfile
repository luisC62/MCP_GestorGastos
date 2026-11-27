FROM python:3.13-slim

EXPOSE 8001

# Install uv.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy the application into the container.
COPY . /app

# Install the application dependencies.
WORKDIR /app
RUN uv sync --frozen --no-cache

# Run the application.
CMD ["uv", "run", "servidor_mcp.py"]
#CMD ["/app/.venv/bin/python", "servidor_mcp.py" "--port", "8001", "--host", "0.0.0.0"]

# To build the docker image type: docker build -t luisc062/misgastos-mcp:v1 .
# To push the image to docker hub (after login) type: docker push luisc062/misgastos-mcp:v1
# To run the docker container type: docker run -p 8001:8001 luisc062/misgastos-mcp:v1
