# Posture Assist

Production-ready posture monitoring stack with a Python backend (FastAPI + MediaPipe + ML classifier) and an Electron desktop UI.

## Features
- Real-time pose inference (MediaPipe) with neck, shoulder, forward-head, and torso metrics.
- ML posture classification (RandomForest) with smoothing and calibration.
- WebSocket stream (`/ws`) and REST control endpoints (start/stop, calibration, settings).
- Data collection loop for labeled samples and offline training scripts.
- Electron UI with live video, posture status, metrics, calibration, settings, and tray controls.

## Project Structure
- `capture.py`, `pose_engine.py`, `posture_analyzer.py`: video capture, pose inference, metric computation.
- `feature_extractor.py`, `smoother.py`, `ml_classifier.py`, `classifier.py`: feature vector, smoothing, ML and rule-based classifiers.
- `calibration.py`, `alert_manager.py`, `session_logger.py`, `stats.py`: calibration baseline, alert debounce, logging, stats.
- `data_collector.py`, `run_collect.py`: collect labeled samples via keyboard (`g`/`b`).
- `trainer/train_model.py`, `trainer/evaluate_model.py`: train and evaluate the RandomForest model, save `posture_model.joblib`.
- `runtime.py`, `api_server.py`, `main.py`: backend server, posture loop, FastAPI + WebSocket.
- `run_live_ml.py`: local live loop using the trained model without the server.
- `posture-ui/`: Electron app (main process, renderer, styles, packaging).

## Requirements
- Python 3.9+ recommended.
- Node.js 18+ for Electron app.
- Python deps (install in a virtual environment):
  ```bash
  pip install mediapipe opencv-python numpy fastapi "uvicorn[standard]" websockets \
      scikit-learn pandas seaborn matplotlib joblib
  ```
- Node deps are installed per `posture-ui/package.json` via `npm install`.

## Backend: Run the server
```bash
cd /Users/sohan/Projects/posture-assist
python main.py
# in another shell, start processing
curl -X POST http://localhost:8000/start
```
Endpoints:
- `GET /health` → status.
- `POST /start` / `POST /stop` → toggle processing.
- `POST /calibrate/add` → add sample (uses latest metrics if body omitted).
- `POST /calibrate/finalize` → finalize baseline.
- `POST /settings` → e.g. `{"cooldown": 3}`.
- WebSocket: `ws://localhost:8000/ws` streams posture state and base64 JPEG frame.

## Backend: Live ML loop (without API)
```bash
python run_live_ml.py
```
Controls in window: `c` add calibration sample, `f` finalize, `Esc` quit.

## Collect labeled data
```bash
python run_collect.py
# Hotkeys while running:
# g -> save "good" sample
# b -> save "bad" sample
# c -> add calibration sample
# f -> finalize calibration
```
Samples append to `posture_dataset.csv`.

## Train and evaluate the model
```bash
python -m trainer.train_model      # trains RandomForest, saves posture_model.joblib
python -m trainer.evaluate_model   # prints metrics and confusion matrix
```

## Electron UI
Run the desktop UI (expects backend at localhost:8000):
```bash
cd /Users/sohan/Projects/posture-assist/posture-ui
npm install
npm start
```
Features:
- Live video preview, posture label with color, metrics display.
- Start/Stop, calibration actions.
- Settings panel (sensitivity slider, cooldown).
- Tray menu with start/stop/show/quit.

Build installers:
```bash
npm run dist
```
Targets configured for macOS dmg, Windows nsis, Linux AppImage.

## Configuration notes
- WebSocket requires `uvicorn[standard]` (or `websockets` installed). If you see “Unsupported upgrade request”, install the extras as shown above and restart the backend.
- Model file: ensure `posture_model.joblib` exists in project root before using ML classifier loops.

## Troubleshooting
- Blank video or camera denial: grant camera permission to Terminal/Cursor/Electron in OS privacy settings.
- High CPU: reduce frame rate by increasing the sleep in `runtime.py` or lowering JPEG quality in `encode_jpeg`.
- Connection refused: confirm backend running on port 8000 and `/start` has been called.

## Next steps
- Optional enhancements: persistent settings (electron-store), auto-launch (electron-auto-launch), sound alerts, trend charts (Chart.js), polishing and code signing.

