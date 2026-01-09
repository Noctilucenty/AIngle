from pathlib import Path
from PIL import Image

UPLOADS = Path("uploads")
ARTIFACTS = Path("artifacts")
UPLOADS.mkdir(exist_ok=True)
ARTIFACTS.mkdir(exist_ok=True)

def load_image(path: str):
    return Image.open(path).convert("RGB")

def save_png(pil_img, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    pil_img.save(path)
    return str(path)
