from fastapi import FastAPI
import logging
from prometheus_client import Counter, generate_latest
from fastapi.responses import Response

app = FastAPI()

# Configure logging to write to a shared volume
logging.basicConfig(
    filename="/logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

REQUEST_COUNTER = Counter("http_requests_total", "Total HTTP Requests")

@app.get("/")
def home():
    logging.info("Root endpoint accessed")
    REQUEST_COUNTER.inc()
    return {"message": "Service running"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
