from sqlalchemy import Column, Integer, String, JSON, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Photo(Base):
    __tablename__ = "photos"
    id = Column(Integer, primary_key=True)
    filename = Column(String, unique=True, nullable=False)
    path = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    analyses = relationship("Analysis", back_populates="photo", cascade="all, delete")

class Analysis(Base):
    __tablename__ = "analyses"
    id = Column(Integer, primary_key=True)
    photo_id = Column(Integer, ForeignKey("photos.id"), nullable=False)
    kind = Column(String, nullable=False)  # "pose" | "depth" | "composition" | "full"
    status = Column(String, default="pending")  # pending|running|done|error
    result = Column(JSON)       # small/summary JSON
    artifacts = Column(JSON)    # paths to files (png/npy/overlay)
    created_at = Column(DateTime, server_default=func.now())
    finished_at = Column(DateTime, nullable=True)
    error = Column(String, nullable=True)

    photo = relationship("Photo", back_populates="analyses")
