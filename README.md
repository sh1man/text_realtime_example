# Text Realtime Example

A simple real-time text processing example built with FastAPI, WebSockets, and Dishka (for Dependency Injection). The application provides a WebSocket endpoint that receives text messages over an asynchronous queue and echoes them back as JSON to the client.

## Features

- **FastAPI**: Used for routing and serving the application.
- **WebSockets**: Facilitates real-time, bi-directional communication between the client and the server.
- **Dishka**: Provides IoC (Inversion of Control) and Dependency Injection.
- **CLI Client**: A Python script is included to easily test the WebSocket endpoint.

## Requirements

- Python >= 3.12
- `uv` (recommended for dependency management)

## Installation

This project manages dependencies via `pyproject.toml` and uses `uv` (as indicated by the `uv.lock` file).

1. Install dependencies:
   ```bash
   uv sync
   ```

2. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```

## Running the Application

### 1. Start the Server

To start the FastAPI server, you can run the `run.py` script as an ASGI factory using `uvicorn`:

```bash
uvicorn text_realtime_example.run:make_app --port 8081 --reload --factory
```

*(Note: The `run.py` file also has a `__main__` block, so running `python text_realtime_example/run.py` may also start the server).*

The WebSocket endpoint will be available at `ws://localhost:8081/text`.

### 2. Run the Client Script

Once the server is running, you can start the interactive client to send and receive messages. Open a new terminal window, ensure your virtual environment is activated, and run:

```bash
python scripts/text_example.py
```

- Type your text and press `Enter`.
- The text will be sent to the server. The server receives it, places it on an `asyncio.Queue`, and echoes it back in a structured JSON format (`{"text": message}`).
- Press `Ctrl+C` to gracefully disconnect and exit.

To specify a different WebSocket URL, use the `--url` argument:
```bash
python scripts/text_example.py --url ws://localhost:8081/text
```

## Project Structure

```text
.
├── pyproject.toml               # Project metadata and dependencies
├── scripts/
│   └── text_example.py          # CLI client for testing the WebSocket endpoint
└── text_realtime_example/
    ├── entrypoint/              # App setup, config.py, and DI registry (Dishka)
    ├── presentation/            # Route definitions, WebSocket connection manager, and /text endpoint
    └── run.py                   # Application factory and ASGI entry point
```
