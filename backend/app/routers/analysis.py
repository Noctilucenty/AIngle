# backend/app/routers/analysis.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from PIL import Image as PILImage
import numpy as np
from typing import Any

from ..db import SessionLocal, Photo, Analysis

router = APIRouter(prefix="/analysis", tags=["analysis"])

# ---------- DB DEP ----------
def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/ping")
def ping():
    return {"ok": True, "router": "analysis v2.2"}

# ---------- UTIL ----------
def _to_int(x: Any) -> int:
    if isinstance(x, bool): return int(x)
    if isinstance(x, (int, np.integer)): return int(x)
    if isinstance(x, (float, np.floating)): return int(round(float(x)))
    return int(round(float(str(x))))

# ---------- POSE ----------
def _pose_keypoints(image_path: str):
    import mediapipe as mp
    mp_pose = mp.solutions.pose

    img = PILImage.open(image_path).convert("RGB")
    w, h = img.size
    w, h = _to_int(w), _to_int(h)

    with mp_pose.Pose(
        static_image_mode=True,
        model_complexity=1,
        min_detection_confidence=0.3,
        min_tracking_confidence=0.3,
    ) as pose:
        res = pose.process(np.array(img))

    if not res.pose_landmarks:
        return {"visible": False, "keypoints": [], "count": 0}

    kps = []
    for lm in res.pose_landmarks.landmark:
        kps.append({
            "x": float(lm.x * w),
            "y": float(lm.y * h),
            "z": float(lm.z),
            "visibility": float(lm.visibility),
        })
    return {"visible": True, "keypoints": kps, "count": len(kps)}

# ---------- DEPTH ----------
_midas_model = None
_midas_tf = None

def _load_midas():
    import torch
    global _midas_model, _midas_tf
    if _midas_model is not None:
        return _midas_model, _midas_tf

    repo = "intel-isl/MiDaS"
    try:
        _midas_model = torch.hub.load(repo, "DPT_Small", trust_repo=True)
        _midas_tf = torch.hub.load(repo, "transforms", trust_repo=True).dpt_transform
    except Exception:
        _midas_model = torch.hub.load(repo, "MiDaS_small", trust_repo=True)
        _midas_tf = torch.hub.load(repo, "transforms", trust_repo=True).small_transform

    _midas_model.eval()
    return _midas_model, _midas_tf

def _depth_stats(image_path: str):
    import torch
    img = PILImage.open(image_path).convert("RGB")
    model, tfm = _load_midas()
    inp = tfm(img).unsqueeze(0)
    with torch.no_grad():
        pred = model(inp)
        d = torch.nn.functional.interpolate(
            pred.unsqueeze(1),
            size=img.size[::-1],
            mode="bicubic",
            align_corners=False,
        ).squeeze().cpu().numpy()
    return {
        "min": float(d.min()),
        "max": float(d.max()),
        "mean": float(d.mean()),
        "std": float(d.std()),
    }

# ---------- COMPOSITION ----------
def _composition_from_pose(img_w: Any, img_h: Any, pose_payload: dict):
    # Guard against PIL Image slipping in
    if isinstance(img_w, PILImage.Image) or isinstance(img_h, PILImage.Image):
        raise RuntimeError(f"composition got Image instead of ints: types=({type(img_w)}, {type(img_h)})")

    img_w = _to_int(img_w)
    img_h = _to_int(img_h)

    if not pose_payload.get("visible"):
        return {"score": 0.2, "thirds": 0.0, "scale": 0.0, "notes": ["no person detected"]}

    xs = [p["x"] for p in pose_payload["keypoints"] if p.get("visibility", 0) > 0.5]
    ys = [p["y"] for p in pose_payload["keypoints"] if p.get("visibility", 0) > 0.5]
    if not xs or not ys:
        return {"score": 0.3, "thirds": 0.0, "scale": 0.0, "notes": ["pose not confident"]}

    x1, x2 = min(xs), max(xs)
    y1, y2 = min(ys), max(ys)
    cx, cy = (x1 + x2) / 2.0, (y1 + y2) / 2.0

    thirds_x = [img_w / 3.0, 2.0 * img_w / 3.0]
    thirds_y = [img_h / 3.0, 2.0 * img_h / 3.0]
    d = min([abs(cx - tx) + abs(cy - ty) for tx in thirds_x for ty in thirds_y])
    thirds = max(0.0, 1.0 - d / ((img_w / 3.0) + (img_h / 3.0)))

    scale = min(1.0, ((x2 - x1) / (0.6 * img_w) + (y2 - y1) / (0.6 * img_h)) / 2.0)

    score = round(0.6 * thirds + 0.4 * scale, 3)
    notes = []
    if thirds < 0.5: notes.append("move subject toward rule-of-thirds points")
    if scale  < 0.5: notes.append("move closer or zoom in")

    return {
        "score": float(score),
        "thirds": float(thirds),
        "scale": float(scale),
        "center": {"x": float(cx), "y": float(cy)},
        "notes": notes,
    }

# ---------- ROUTES ----------
@router.post("/pose/{photo_id}")
def analyze_pose(photo_id: int, db: Session = Depends(get_db)):
    photo = db.get(Photo, photo_id)
    if not photo: raise HTTPException(404, "photo not found")
    try:
        payload = _pose_keypoints(photo.stored_path)
        db.add(Analysis(photo_id=photo_id, kind="pose", payload=payload)); db.commit()
        return payload
    except Exception as e:
        raise HTTPException(500, f"pose error: {e}")

@router.post("/depth/{photo_id}")
def analyze_depth(photo_id: int, db: Session = Depends(get_db)):
    photo = db.get(Photo, photo_id)
    if not photo: raise HTTPException(404, "photo not found")
    try:
        stats = _depth_stats(photo.stored_path)
        payload = {"stats": stats}
        db.add(Analysis(photo_id=photo_id, kind="depth", payload=payload)); db.commit()
        return payload
    except Exception as e:
        raise HTTPException(500, f"depth error: {e}. First run needs internet for model download.")

@router.post("/full/{photo_id}")
def analyze_full(photo_id: int, db: Session = Depends(get_db)):
    photo = db.get(Photo, photo_id)
    if not photo: raise HTTPException(404, "photo not found")
    try:
        pose = _pose_keypoints(photo.stored_path)

        img = PILImage.open(photo.stored_path).convert("RGB")
        img_w, img_h = img.size  # ints only

        depth = {"stats": _depth_stats(photo.stored_path)}
        comp = _composition_from_pose(img_w, img_h, pose)

        payload = {"pose": pose, "depth": depth, "composition": comp}
        db.add(Analysis(photo_id=photo_id, kind="full", payload=payload)); db.commit()
        return payload
    except Exception as e:
        raise HTTPException(500, f"full error: {e}")
