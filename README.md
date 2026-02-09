# FastAPI SSE & WebSocket Demo

A minimal FastAPI application demonstrating real-time server-client communication using **Server-Sent Events (SSE)** and **WebSockets**.

## Features

- **Server-Sent Events (SSE)** — The server pushes an auto-incrementing counter event to the browser every 2 seconds via the `/sse` endpoint.
- **WebSocket Echo** — A bidirectional WebSocket connection on `/ws` that echoes back any message you send.
- **Built-in HTML UI** — A single-page frontend served at `/` to interact with both protocols, no separate frontend setup needed.

## Prerequisites

- Python 3.8+

## Setup

```bash
# Clone the repository
git clone <repo-url>
cd SSE-Socket

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

You will also need **uvicorn** to run the server:

```bash
pip install uvicorn
```

## Running the Server

```bash
uvicorn sse_socket:app --reload
```

The application starts at **http://127.0.0.1:8000**.

## Endpoints

| Endpoint | Protocol | Description |
|----------|----------|-------------|
| `GET /` | HTTP | Serves the HTML demo page |
| `GET /sse` | SSE | Streams incrementing counter events every 2 seconds |
| `WS /ws` | WebSocket | Accepts text messages and echoes them back |

## Usage

1. Start the server with `uvicorn sse_socket:app --reload`.
2. Open **http://127.0.0.1:8000** in your browser.
3. The SSE section will automatically start displaying server-pushed events.
4. Type a message in the WebSocket input field and click **Send** to see the echoed response.


## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — Web framework
- [Uvicorn](https://www.uvicorn.org/) — ASGI server
- [Starlette](https://www.starlette.io/) — StreamingResponse & WebSocket support
