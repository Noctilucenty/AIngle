import mediapipe as mp
import numpy as np
from PIL import ImageDraw

mp_pose = mp.solutions.pose

def run_pose(pil_img):
    w, h = pil_img.size
    with mp_pose.Pose(static_image_mode=True, model_complexity=1) as pose:
        rgb = np.array(pil_img)
        res = pose.process(rgb)
        if not res.pose_landmarks:
            return {"keypoints": [], "visible_ratio": 0.0}, None

        pts = []
        vis = []
        for lm in res.pose_landmarks.landmark:
            x, y, v = lm.x * w, lm.y * h, lm.visibility
            pts.append([float(x), float(y), float(v)])
            vis.append(v)

        # optional overlay
        overlay = pil_img.copy()
        draw = ImageDraw.Draw(overlay)
        for x, y, v in [(p[0], p[1], p[2]) for p in pts if p[2] > 0.5]:
            r = 3
            draw.ellipse((x-r, y-r, x+r, y+r))
        return (
            {"keypoints": pts, "visible_ratio": float(np.mean(vis))},
            overlay
        )
