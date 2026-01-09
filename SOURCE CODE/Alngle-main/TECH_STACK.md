# AIngle Tech Stack - Decision Document

**Last Updated**: October 28, 2025  
**Version**: 1.0

This document explains the technology choices for AIngle and the rationale behind each decision.

---

## Executive Summary

**Mobile App**: React Native (cross-platform)  
**Backend**: Python FastAPI  
**Database**: PostgreSQL + Redis  
**AI/ML**: PyTorch with pre-trained models  
**AR Framework**: ARKit (iOS) + ARCore (Android)  
**Infrastructure**: AWS/GCP (cloud-agnostic design)

---

## 1. Mobile Application

### Decision: React Native

**Chosen**: ✅ React Native 0.73+

**Alternatives Considered**:
- Flutter
- Native iOS (Swift) + Native Android (Kotlin)

**Rationale**:

| Factor | React Native | Flutter | Native |
|--------|-------------|---------|--------|
| **Development Speed** | ⭐⭐⭐⭐⭐ Single codebase | ⭐⭐⭐⭐⭐ Single codebase | ⭐⭐ Two codebases |
| **AR Support** | ⭐⭐⭐⭐ Good libraries exist | ⭐⭐⭐ Growing support | ⭐⭐⭐⭐⭐ Best native support |
| **ML Integration** | ⭐⭐⭐⭐ TFLite, ONNX support | ⭐⭐⭐⭐ TFLite support | ⭐⭐⭐⭐⭐ CoreML, ML Kit |
| **Performance** | ⭐⭐⭐⭐ Very good | ⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐⭐ Best |
| **Community** | ⭐⭐⭐⭐⭐ Huge | ⭐⭐⭐⭐ Growing | ⭐⭐⭐⭐ Mature |
| **Team Expertise** | ⭐⭐⭐⭐⭐ JS widely known | ⭐⭐⭐ Dart less common | ⭐⭐⭐ Requires 2 specialists |
| **App Size** | ⭐⭐⭐ ~40-60MB | ⭐⭐⭐ ~30-50MB | ⭐⭐⭐⭐ ~20-40MB |

**Why React Native?**
1. **Single codebase** for iOS and Android → faster development
2. **Large ecosystem** of AR libraries (`viro-react`, native bridges)
3. **JavaScript/TypeScript** → easier to find developers
4. **Hot reload** → faster iteration during development
5. **Good enough performance** for our use case (AR at 30 FPS is achievable)
6. **Cost-effective** for MVP → can switch to native later if needed

**Trade-offs Accepted**:
- Slightly lower performance than native (mitigated by optimization)
- Dependency on third-party AR bridges (using well-maintained libraries)

---

## 2. AR Framework

### Decision: ARKit (iOS) + ARCore (Android)

**Chosen**: ✅ ARKit 6+ and ARCore 1.40+

**Alternatives Considered**:
- Unity with AR Foundation
- 8th Wall (web-based AR)
- Snapchat Lens Studio

**Rationale**:

| Factor | ARKit/ARCore | Unity AR | 8th Wall |
|--------|-------------|----------|----------|
| **Native Integration** | ⭐⭐⭐⭐⭐ Direct OS support | ⭐⭐⭐ Via Unity bridge | ⭐⭐ Web-based |
| **Performance** | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐ Good | ⭐⭐⭐ Moderate |
| **App Size** | ⭐⭐⭐⭐ Minimal overhead | ⭐⭐ Unity adds 50-100MB | ⭐⭐⭐⭐ Web bundle |
| **Features** | ⭐⭐⭐⭐⭐ Full feature set | ⭐⭐⭐⭐⭐ Full feature set | ⭐⭐⭐ Limited |
| **Learning Curve** | ⭐⭐⭐⭐ Moderate | ⭐⭐ Steep (Unity) | ⭐⭐⭐⭐ Easy |

**Why ARKit/ARCore?**
1. **Best performance** - direct OS integration
2. **Smallest app size** - no game engine overhead
3. **Latest features** - plane detection, image tracking, depth API
4. **Free** - no licensing costs
5. **React Native bridges available** - `viro-react`, custom bridges

**Implementation Approach**:
- Use `viro-react` for unified AR interface
- Fall back to native modules if needed for advanced features
- Progressive enhancement: basic features work on all devices, advanced features on newer devices

---

## 3. Backend Framework

### Decision: Python FastAPI

**Chosen**: ✅ FastAPI with Python 3.10+

**Alternatives Considered**:
- Node.js + Express
- Django
- Flask

**Rationale**:

| Factor | FastAPI | Node.js | Django | Flask |
|--------|---------|---------|--------|-------|
| **ML Integration** | ⭐⭐⭐⭐⭐ Native Python | ⭐⭐ Via spawn/API | ⭐⭐⭐⭐⭐ Native Python | ⭐⭐⭐⭐ Native Python |
| **Performance** | ⭐⭐⭐⭐⭐ Very fast (async) | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐ Slower | ⭐⭐⭐ Moderate |
| **Type Safety** | ⭐⭐⭐⭐⭐ Pydantic | ⭐⭐⭐⭐ TypeScript | ⭐⭐⭐ Optional | ⭐⭐ Manual |
| **API Docs** | ⭐⭐⭐⭐⭐ Auto-generated | ⭐⭐⭐ Manual (Swagger) | ⭐⭐⭐⭐ DRF has it | ⭐⭐ Manual |
| **Async Support** | ⭐⭐⭐⭐⭐ Built-in | ⭐⭐⭐⭐⭐ Native | ⭐⭐⭐⭐ Added in 3.1 | ⭐⭐ Via extensions |
| **Learning Curve** | ⭐⭐⭐⭐ Easy | ⭐⭐⭐⭐⭐ Very easy | ⭐⭐⭐ Moderate | ⭐⭐⭐⭐⭐ Very easy |

**Why FastAPI?**
1. **Best for ML/AI** - PyTorch, TensorFlow run natively in Python
2. **Automatic API docs** - Swagger UI and ReDoc out of the box
3. **Type safety** - Pydantic models catch errors early
4. **Fast** - comparable to Node.js (thanks to async/await)
5. **Modern** - async/await, type hints, dependency injection
6. **Great for prototyping** - quick to build and iterate

**Architecture Pattern**:
```python
app/
├── api/           # API endpoints (routes)
├── models/        # Database models (SQLAlchemy)
├── schemas/       # Pydantic schemas (validation)
├── services/      # Business logic (AI, image processing)
├── utils/         # Helper functions
└── main.py        # FastAPI app initialization
```

---

## 4. AI/ML Models

### Pose Estimation

**Chosen**: ✅ MediaPipe Pose

**Alternatives**:
- OpenPose
- AlphaPose
- HRNet

| Factor | MediaPipe | OpenPose | AlphaPose | HRNet |
|--------|-----------|----------|-----------|-------|
| **Speed** | ⭐⭐⭐⭐⭐ Real-time | ⭐⭐⭐ Moderate | ⭐⭐⭐ Moderate | ⭐⭐⭐ Moderate |
| **Accuracy** | ⭐⭐⭐⭐ Good | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐⭐ Excellent |
| **Model Size** | ⭐⭐⭐⭐⭐ ~3MB | ⭐⭐ ~200MB | ⭐⭐ ~200MB | ⭐⭐ ~150MB |
| **Mobile Support** | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐ Manual porting | ⭐⭐ Manual porting | ⭐⭐⭐ TFLite available |
| **Ease of Use** | ⭐⭐⭐⭐⭐ Pre-built | ⭐⭐⭐ Requires setup | ⭐⭐⭐ Requires setup | ⭐⭐⭐ Requires setup |
| **License** | ✅ Apache 2.0 | ✅ Apache 2.0 | ✅ GPL-3.0 | ✅ MIT |

**Why MediaPipe Pose?**
- **Lightweight** - runs on mobile devices in real-time
- **Pre-built** - Google provides ready-to-use models
- **Cross-platform** - Python, iOS (CoreML), Android (TFLite)
- **Good enough accuracy** - 33 keypoints, sufficient for our use case
- **Free** - Apache 2.0 license

**Keypoints Provided** (33 total):
- Face: nose, eyes, ears, mouth
- Torso: shoulders, elbows, wrists, hips
- Hands: thumb, index, pinky (left & right)
- Legs: knees, ankles, heels, feet

### Depth Estimation

**Chosen**: ✅ MiDaS v3.1 (small model)

**Alternatives**:
- DPT (Dense Prediction Transformer)
- MegaDepth
- LeReS

| Factor | MiDaS v3.1 | DPT | MegaDepth | LeReS |
|--------|-----------|-----|-----------|-------|
| **Speed** | ⭐⭐⭐⭐ Fast | ⭐⭐⭐ Moderate | ⭐⭐ Slow | ⭐⭐⭐ Moderate |
| **Accuracy** | ⭐⭐⭐⭐ Good | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐ Good | ⭐⭐⭐⭐⭐ Excellent |
| **Model Size** | ⭐⭐⭐⭐ ~100MB | ⭐⭐ ~500MB | ⭐⭐⭐ ~200MB | ⭐⭐ ~400MB |
| **Relative Depth** | ✅ Yes | ✅ Yes | ❌ Absolute | ✅ Yes |
| **Ease of Use** | ⭐⭐⭐⭐⭐ PyTorch Hub | ⭐⭐⭐⭐ Hugging Face | ⭐⭐ Manual | ⭐⭐⭐ GitHub |

**Why MiDaS?**
- **Relative depth is sufficient** - we only need depth ordering, not metric depth
- **Fast inference** - ~100ms per image on GPU
- **Pre-trained** - available on PyTorch Hub
- **Robust** - works on various scenes (indoor, outdoor, people, objects)

**Usage**:
```python
import torch
model = torch.hub.load("intel-isl/MiDaS", "MiDaS_small")
depth = model(image)  # Returns normalized depth map
```

### Object Detection (Optional for v1.1)

**Chosen**: 🔄 YOLOv8-nano (for future use)

**Why YOLOv8-nano?**
- Fastest YOLO variant
- ~6MB model size
- Real-time on mobile
- Good for detecting objects in scenes (for object placement guidance feature)

---

## 5. Database

### Primary Database

**Chosen**: ✅ PostgreSQL 15+

**Alternatives**:
- MySQL
- MongoDB
- SQLite

**Why PostgreSQL?**
1. **JSONB support** - store pose keypoints, composition metadata efficiently
2. **Full-text search** - for future photo search feature
3. **Mature** - rock-solid reliability
4. **Free and open-source**
5. **Great ORM support** - SQLAlchemy works perfectly

**Schema Example**:
```sql
CREATE TABLE composition_profiles (
    id UUID PRIMARY KEY,
    photo_id UUID REFERENCES reference_photos(id),
    pose_keypoints JSONB,  -- {"nose": {"x": 0.5, "y": 0.3, "z": 0.1}, ...}
    depth_map_url VARCHAR(500),
    camera_params JSONB,   -- {"fov": 60, "pitch": -5, "yaw": 0, ...}
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Cache Layer

**Chosen**: ✅ Redis 7+

**Why Redis?**
1. **Fast** - in-memory, sub-millisecond latency
2. **Caching** - cache API responses, analysis results
3. **Session storage** - user sessions, auth tokens
4. **Task queue** - with Celery for async processing

---

## 6. Infrastructure & DevOps

### Cloud Provider

**Chosen**: 🔄 Cloud-agnostic (AWS recommended, but supports GCP/Azure)

**Infrastructure Components**:

| Component | AWS | GCP | Azure |
|-----------|-----|-----|-------|
| **Compute** | EC2 / ECS | Compute Engine / Cloud Run | VM / Container Instances |
| **GPU** | p3.2xlarge (V100) | n1-standard-4 + T4 | NC-series |
| **Database** | RDS PostgreSQL | Cloud SQL | Azure Database |
| **Cache** | ElastiCache Redis | Memorystore | Azure Cache |
| **Storage** | S3 | Cloud Storage | Blob Storage |
| **CDN** | CloudFront | Cloud CDN | Azure CDN |

**Cost Estimate** (for 1,000 active users):
- Compute: $100-150/month
- GPU inference: $200-300/month
- Database: $50/month
- Storage: $20/month
- CDN: $10-20/month
- **Total**: ~$400-500/month

**Recommendation**: Start with AWS (most mature ML ecosystem), use Terraform for infrastructure-as-code to remain portable.

### CI/CD

**Chosen**: ✅ GitHub Actions

**Why GitHub Actions?**
- Free for public repos
- Built into GitHub
- Good mobile and Docker support
- Easy to set up

**Pipelines**:
1. **Backend**: Lint → Test → Build Docker image → Deploy
2. **Mobile iOS**: Lint → Test → Build → Upload to TestFlight
3. **Mobile Android**: Lint → Test → Build → Upload to Play Console

---

## 7. Development Tools

### Code Quality

**Backend**:
- **Linting**: Flake8, Black (auto-formatter)
- **Type checking**: mypy
- **Testing**: pytest

**Mobile**:
- **Linting**: ESLint
- **Formatting**: Prettier
- **Type checking**: TypeScript
- **Testing**: Jest, Detox (E2E)

### Monitoring & Analytics

**Chosen**:
- **Error tracking**: Sentry (free tier: 5,000 events/month)
- **Analytics**: Firebase Analytics (free, unlimited)
- **Performance**: Firebase Performance Monitoring
- **Logs**: CloudWatch / Stackdriver

---

## 8. Third-Party Services

### Authentication (Future)

**Options**:
- Firebase Auth (easy, free tier)
- Auth0 (more features, paid)
- Custom JWT (full control)

**Recommendation**: Start with custom JWT (simple), migrate to Firebase Auth if needed.

### Storage

**Chosen**: Cloud object storage (S3 / Cloud Storage)

**Why not database BLOB storage?**
- Photos are large (5-20MB each)
- Separate storage scales better
- Easier to serve via CDN

### Analytics

**Chosen**: Firebase Analytics

**Tracking**:
- Photo uploads
- Analysis completions
- AR sessions
- Feature usage
- User retention

---

## Technology Risk Assessment

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| React Native AR performance issues | Medium | High | Extensive testing, native fallback option |
| ML model accuracy insufficient | Low | Medium | Use proven models, allow manual adjustments |
| Backend scaling issues | Medium | Medium | Auto-scaling, load testing |
| Third-party library abandonment | Low | Medium | Choose well-maintained libraries with fallbacks |
| App store rejection | Low | High | Follow guidelines strictly, have backup plan |

---

## Future Considerations (v2.0+)

### Potential Tech Additions

1. **Real-time collaboration**
   - WebRTC for live remote photography assistance
   - Multiple users guiding same photo shoot

2. **Advanced ML**
   - Generative AI for composition suggestions
   - Style transfer for aesthetic recommendations
   - Lighting estimation and virtual lighting

3. **Social features**
   - Cloud-based photo gallery
   - Community reference photo library
   - Photo challenges and competitions

4. **Platform expansion**
   - Web app (limited features)
   - Desktop app for photographers
   - Integration with DSLR cameras

---

## Conclusion

This tech stack balances:
- ✅ **Development speed** (single codebase mobile app)
- ✅ **Performance** (native AR, optimized ML models)
- ✅ **Cost** (open-source, cloud-efficient)
- ✅ **Scalability** (microservices-ready architecture)
- ✅ **Maintainability** (popular technologies, good docs)

The stack is **production-ready** for an MVP and can **scale** to millions of users with proper infrastructure investment.

---

**Questions or suggestions?** Open an issue or discussion in the repository.

**Last reviewed**: October 28, 2025  
**Next review**: After MVP launch (Week 16+)

