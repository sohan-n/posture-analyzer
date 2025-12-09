import asyncio
from typing import Dict, Any

from fastapi import Body, FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

from alert_manager import AlertManager
from calibration import Calibrator


app = FastAPI()

# allow UI (Electron/React/anything)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global shared state
clients = set()
server_running = False
posture_state: Dict[str, Any] = {"label": "unknown", "metrics": {}, "issues": []}
calibrator = Calibrator()
alerter = AlertManager()


@app.get("/health")
def health():
    return {"status": "ok", "server_running": server_running}


@app.post("/start")
def start_camera():
    global server_running
    server_running = True
    return {"success": True}


@app.post("/stop")
def stop_camera():
    global server_running
    server_running = False
    return {"success": True}


@app.post("/calibrate/add")
def add_calibration_sample(metrics: dict = Body(None)):
    """
    Adds a calibration sample. If metrics not provided, uses last posture_state metrics.
    """
    sample = metrics or posture_state.get("metrics", {})
    if not sample:
        return {"added": False, "reason": "no metrics available"}
    calibrator.add_sample(sample)
    return {"added": True}


@app.post("/calibrate/finalize")
def finalize_calibration():
    calibrator.finalize()
    return {"calibrated": calibrator.calibrated}


@app.post("/settings")
def update_settings(settings: dict = Body(...)):
    if "cooldown" in settings:
        alerter.cooldown = settings["cooldown"]
    return {"success": True}


@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    clients.add(ws)
    try:
        while True:
            await ws.send_json(posture_state)
            await asyncio.sleep(0.05)  # ~20 FPS updates
    except Exception:
        clients.discard(ws)

