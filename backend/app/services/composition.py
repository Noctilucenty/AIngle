import numpy as np

def thirds_score_bbox(bbox, w, h):
    # bbox = (x_min, y_min, x_max, y_max)
    x1,y1,x2,y2 = bbox
    cx, cy = (x1+x2)/2, (y1+y2)/2
    thirds_x = [w/3, 2*w/3]; thirds_y = [h/3, 2*h/3]
    d = min([abs(cx-tx) for tx in thirds_x]) + min([abs(cy-ty) for ty in thirds_y])
    norm = (w+h)/2
    return float(max(0.0, 1.0 - d/norm))  # 0..1

def headroom_score(bbox, h):
    # more headroom (space above) is often better up to ~10–20%
    _, y1, _, _ = bbox
    headroom = y1 / h
    return float(1.0 - abs(headroom - 0.12) / 0.12)  # peak near 12%

def compute(pose_keypoints, img_w, img_h):
    # crude person bbox from visible keypoints
    pts = np.array([[x,y] for x,y,v in pose_keypoints if v>0.5])
    if pts.size == 0:
        return {"thirds": 0.0, "headroom": 0.0, "notes": ["No person detected"]}

    x1,y1 = pts.min(axis=0); x2,y2 = pts.max(axis=0)
    bbox = (float(x1), float(y1), float(x2), float(y2))

    thirds = thirds_score_bbox(bbox, img_w, img_h)
    head = headroom_score(bbox, img_h)
    overall = 0.6*thirds + 0.4*head

    notes = []
    if thirds < 0.5: notes.append("Move subject toward rule-of-thirds intersections.")
    if head < 0.5: notes.append("Adjust headroom; leave ~10–15% above head.")

    return {"bbox": bbox, "thirds": thirds, "headroom": head, "score": overall, "notes": notes}
