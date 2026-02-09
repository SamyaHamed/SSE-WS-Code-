from fastapi import FastAPI, WebSocket, Request
from fastapi.responses import HTMLResponse, StreamingResponse
import time
import asyncio

app = FastAPI()

def event_generator():
    counter = 0
    while True:
        counter += 1
        yield f"data: Event {counter}\n\n"
        time.sleep(2)

@app.get("/sse")
def sse_endpoint():
    return StreamingResponse(event_generator(), media_type="text/event-stream")

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    while True:
        data = await ws.receive_text()
        await ws.send_text(f"Server echo: {data}")


@app.get("/", response_class=HTMLResponse)
def get():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>FastAPI SSE & WebSocket Demo</title>
    </head>
    <body>
        <h1>Server-Sent Events (SSE)</h1>
        <div id="sse"></div>

        <h1>WebSocket</h1>
        <input id="wsInput" type="text" placeholder="Type message">
        <button onclick="sendWS()">Send</button>
        <div id="wsMessages"></div>

        <script>
            const sseDiv = document.getElementById("sse");
            const source = new EventSource("/sse");
            source.onmessage = function(event) {
                sseDiv.innerHTML += event.data + "<br>";
            };

         
            const wsDiv = document.getElementById("wsMessages");
            const ws = new WebSocket("ws://" + location.host + "/ws");

            ws.onmessage = function(event) {
                wsDiv.innerHTML += event.data + "<br>";
            };

            function sendWS() {
                const input = document.getElementById("wsInput");
                ws.send(input.value);
                input.value = "";
            }
        </script>
    </body>
    </html>
    """
