"""Opt-in research inference; no persistent request storage."""
import os, json, time
from pathlib import Path
import numpy as np
import pandas as pd
import joblib
from fastapi import FastAPI, WebSocket
from rhythm import features

app = FastAPI()
ORIGIN = os.getenv("INTERVAL_ORIGIN", "https://veraghazaryan.github.io")
MODEL_PATH = Path(os.getenv("INTERVAL_MODEL_PATH", str(Path(__file__).with_name("model.joblib"))))
bundle = joblib.load(MODEL_PATH) if MODEL_PATH.is_file() else None

@app.get("/")
@app.get("/health")
def health():
    return {"ready": bundle is not None, "mode": "closed-set research"}

@app.websocket("/ws")
async def inference(ws: WebSocket):
    if ws.headers.get("origin") != ORIGIN or bundle is None:
        await ws.close(code=1008)
        return
    await ws.accept()
    last = 0.0
    try:
        while True:
            raw = await ws.receive_text()
            if len(raw) > 80000:
                await ws.close(code=1009)
                return
            now = time.monotonic()
            if now - last < 0.25:
                continue
            last = now
            try:
                req = json.loads(raw)
                pairs = np.asarray(req["pairs"], dtype=float)
                if pairs.ndim != 2 or pairs.shape[1] != 2 or not 40 <= len(pairs) <= 800 or not np.isfinite(pairs).all():
                    raise ValueError()
                pairs = pairs[np.argsort(pairs[:, 0])]
                holds = pairs[:, 1] - pairs[:, 0]
                if np.min(holds) < 5 or np.max(holds) > 1000:
                    raise ValueError()
                model, cols = bundle["model"], bundle["features"]
                starts = list(range(0, len(pairs)-39, 40))
                starts[-1] = len(pairs)-40
                frame = pd.DataFrame([features(pairs[i:i+40]) for i in starts])
                scores = model.predict_proba(frame[cols]).mean(axis=0)
                order = np.argsort(-scores)[:3]
                await ws.send_json({"epoch":req["epoch"],"serial":req["serial"],"ranking":[{"label":str(model.classes_[i]),"score":float(scores[i])} for i in order]})
            except (ValueError, TypeError, KeyError, OverflowError):
                await ws.send_json({"error":"Invalid sample"})
    except Exception:
        # Disconnects must not log user samples.
        return
