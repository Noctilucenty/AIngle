import torch
import torchvision.transforms as T
import numpy as np
from PIL import Image
from ..utils.cache import singleton

def _load_midas():
    m = torch.hub.load("intel-isl/MiDaS", "DPT_Small", pretrained=True)
    m.eval()
    transforms = torch.hub.load("intel-isl/MiDaS", "transforms").dpt_transform
    return m, transforms

def run_depth(pil_img: Image.Image):
    model, tfm = singleton("midas", _load_midas)
    inp = tfm(pil_img).unsqueeze(0)
    with torch.no_grad():
        pred = model(inp)
        depth = torch.nn.functional.interpolate(
            pred.unsqueeze(1), size=pil_img.size[::-1], mode="bicubic", align_corners=False
        ).squeeze().cpu().numpy()

    # normalize to 0..255 for preview
    d = depth
    d_norm = (d - d.min()) / (d.max() - d.min() + 1e-8)
    d_u8 = (d_norm * 255).astype(np.uint8)
    meta = {
        "min": float(d.min()),
        "max": float(d.max()),
        "mean": float(d.mean()),
        "std": float(d.std()),
    }
    return d, d_u8, meta
