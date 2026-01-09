# backend/app/main.py
from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from pathlib import Path
import os, uuid, shutil

from .db import SessionLocal, init_db, Photo
from .routers import analysis   # <- our only analysis integration

app = FastAPI(title="AIngle Backend", version="0.1.0")
init_db()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True,
    allow_methods=["*"], allow_headers=["*"],
)

# DB dependency
def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Health
class Health(BaseModel):
    status: str

@app.get("/health", response_model=Health)
def health():
    return {"status": "healthy"}

# Upload dir under backend/uploads
UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@app.post("/upload")
async def upload_reference(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    ext = os.path.splitext(file.filename)[1].lower() or ".jpg"
    new_name = f"{uuid.uuid4().hex}{ext}"
    dest = UPLOAD_DIR / new_name
    with dest.open("wb") as f:
        shutil.copyfileobj(file.file, f)

    photo = Photo(filename=file.filename, stored_path=str(dest))
    db.add(photo); db.commit(); db.refresh(photo)

    print(f"[UPLOAD] {file.filename} -> {dest} ({dest.stat().st_size} bytes)")
    return {"photo_id": photo.id, "filename": file.filename, "stored": new_name}

# (Optional) list photos for debugging
@app.get("/photos")
def list_photos(db: Session = Depends(get_db)):
    return [{"id": p.id, "filename": p.filename} for p in db.query(Photo).all()]

# Mount analysis routes (must be AFTER app creation)
app.include_router(analysis.router)
