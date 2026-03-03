# server.py
from fastapi import FastAPI
from math_server import mcp as math_mcp
from echo_server import mcp as echo_mcp

app = FastAPI()

# Mount stateless MCP tools
app.mount("/math", math_mcp.streamable_http_app())
app.mount("/echo", echo_mcp.streamable_http_app())

@app.get("/")
def root():
    return {"status": "running"}