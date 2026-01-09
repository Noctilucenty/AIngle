from pathlib import Path
from datetime import datetime
import json, numpy as np
from PIL import Image
from sqlalchemy.orm import Session
from ..models import Analysis, Photo
from ..utils.io import load_image, save_png
from .pose import run_pose
from .depth import run_depth
from .composition import compute

def analyze_pose(db: Session, photo: Photo, analysis: Analysis):
    img = load_image(photo.path)
    result, overlay = run_pose(img)
    arts = {}
    if overlay:
        p = Path(f"artifacts/pose/{photo.id}.png")
        arts["pose_overlay"] = save_png(overlay, p)
    analysis.result = result
    analysis.artifacts = arts
    analysis.status = "done"
    analysis.finished_at = datetime.utcnow()

def analyze_depth(db: Session, photo: Photo, analysis: Analysis):
    img = load_image(photo.path)
    depth, d_u8, meta = run_depth(img)
    arts = {}
    npy_path = Path(f"artifacts/depth/{photo.id}.npy")
    png_path = Path(f"artifacts/depth/{photo.id}.png")
    npy_path.parent.mkdir(parents=True, exist_ok=True)
    np.save(npy_path, depth)
    arts["depth_npy"] = str(npy_path)
    arts["depth_png"] = save_png(Image.fromarray(d_u8), png_path)
    analysis.result = {"stats": meta}
    analysis.artifacts = arts
    analysis.status = "done"
    analysis.finished_at = datetime.utcnow()

def analyze_full(db: Session, photo: Photo, analysis: Analysis):
    img = load_image(photo.path)
    # pose
    pose_res, _overlay = run_pose(img)
    # depth
    depth_arr, depth_u8, meta = run_depth(img)
    # comp
    w, h = img.size
    comp_res = compute(pose_res.get("keypoints", []), w, h)

    # save artifacts
    arts = {}
    from ..utils.io import save_png
    from PIL import Image
    depth_png = Path(f"artifacts/full/depth_{photo.id}.png")
    arts["depth_png"] = save_png(Image.fromarray(depth_u8), depth_png)

    analysis.result = {"pose": pose_res, "depth_stats": meta, "composition": comp_res}
    analysis.artifacts = arts
    analysis.status = "done"
    analysis.finished_at = datetime.utcnow()
