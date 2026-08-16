from fastapi import FastAPI
import platform
import socket
import time

app = FastAPI()


@app.get("/")
def root():
    return {
        "service": "treefam-http",
        "message": "Hello from TreeFam HTTP service",
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "python": platform.python_version(),
        "time": time.ctime()
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }
