# AIngle - AI-Powered AR Photo Composition Assistant

> **"Never miss the perfect shot again"**

AIngle helps anyone take professional-quality, aesthetically pleasing photos by providing real-time AR guidance to recreate the composition, pose, and framing of reference images.

---

## 📸 What is AIngle?

AIngle transforms your smartphone into an intelligent photography assistant. Simply show the app a reference photo you admire (from your gallery, Pinterest, Instagram, etc.), and the app will guide you in real-time to recreate that exact composition using AR overlays.

### Key Features

1. **Reference Photo Analysis** - AI extracts composition details:
   - Subject pose and positioning
   - Camera angle and orientation
   - Depth and distance from subject
   - Framing and rule-of-thirds alignment
   - Lighting conditions

2. **Real-Time AR Guidance** - Visual cues overlay on live camera:
   - Ghost silhouette showing desired subject position
   - Directional arrows for camera movement
   - Distance indicators (move closer/farther)
   - Tilt/rotation guidance
   - Grid lines and composition markers

3. **Smart Feedback System**:
   - Real-time alignment score
   - Voice/haptic feedback when composition matches
   - Side-by-side comparison mode

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        MOBILE APP                            │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              User Interface Layer                     │   │
│  │  • Photo Upload  • Camera View  • AR Overlay UI      │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↕                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              AR Rendering Engine                      │   │
│  │  • ARKit (iOS) / ARCore (Android)                    │   │
│  │  • Real-time camera feed processing                  │   │
│  │  • 3D overlay rendering (ghosts, arrows, markers)    │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↕                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │         On-Device ML Processing (Real-time)          │   │
│  │  • Pose detection (MediaPipe)                        │   │
│  │  • Object detection (YOLO-tiny)                      │   │
│  │  • Composition matching algorithm                    │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↕ ↕ ↕
                    (Upload Reference Photo)
                            ↕ ↕ ↕
┌─────────────────────────────────────────────────────────────┐
│                      CLOUD BACKEND                           │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                  API Gateway                          │   │
│  │  • REST API (FastAPI)                                │   │
│  │  • Authentication & User Management                  │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↕                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │          AI Analysis Service (Heavy Compute)         │   │
│  │  • Pose Estimation (OpenPose / MediaPipe)            │   │
│  │  • Depth Map Generation (MiDaS / DPT)               │   │
│  │  • Scene Understanding (CLIP)                        │   │
│  │  • Composition Analysis Engine                       │   │
│  │  • Camera Parameter Extraction (EXIF + AI)           │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↕                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              Data Storage                             │   │
│  │  • User photos & metadata (S3 / Cloud Storage)       │   │
│  │  • Extracted composition profiles (Database)         │   │
│  │  • Pre-trained ML models (Model Registry)            │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow

1. **Reference Photo Upload**:
   - User uploads reference photo → Cloud backend
   - AI models extract composition metadata:
     - Pose keypoints (17-33 points per person)
     - Depth map (relative distances)
     - Camera parameters (FOV, tilt, rotation)
     - Object bounding boxes
     - Composition grid alignment
   - Processed data sent back to mobile app

2. **Real-Time AR Guidance**:
   - Live camera feed → On-device ML (lightweight models)
   - Compare current frame with target composition
   - Calculate delta (position, angle, distance differences)
   - Render AR overlays based on deltas
   - Update at 30-60 FPS

---

## 🛠️ Tech Stack

### Mobile App (Cross-Platform Approach)

**Option 1: React Native (Recommended for MVP)**
- **Framework**: React Native 0.73+
- **AR Libraries**: 
  - `react-native-arkit` (iOS)
  - `react-native-arcore` (Android)
  - `viro-react` (unified AR framework)
- **ML on Device**: TensorFlow Lite / ONNX Runtime
- **Camera**: `react-native-vision-camera`
- **UI**: React Native Paper / NativeBase

**Option 2: Flutter (Alternative)**
- **Framework**: Flutter 3.x
- **AR**: `arcore_flutter_plugin`, `arkit_plugin`
- **ML**: `tflite_flutter`
- **Camera**: `camera` package

**Option 3: Native (Best Performance, More Dev Time)**
- **iOS**: Swift + SwiftUI + ARKit + CoreML
- **Android**: Kotlin + Jetpack Compose + ARCore + ML Kit

### Backend Services

**API Server**
- **Framework**: Python FastAPI (async, fast, easy ML integration)
- **Alternative**: Node.js + Express (if team prefers JS)

**AI/ML Stack**
- **Language**: Python 3.10+
- **Framework**: PyTorch (model training/inference)
- **Inference Server**: TorchServe / TensorFlow Serving
- **GPU**: NVIDIA GPUs with CUDA support

**Key Models**
| Task | Model | Size | Speed |
|------|-------|------|-------|
| Pose Estimation | MediaPipe Pose | ~3MB | Real-time |
| Depth Estimation | MiDaS v3.1 | ~100MB | ~100ms/frame |
| Object Detection | YOLOv8-nano | ~6MB | Real-time |
| Scene Understanding | CLIP ViT-B/32 | ~350MB | ~50ms/frame |
| Semantic Segmentation | DeepLabV3 | ~10MB (mobile) | Real-time |

### Infrastructure

**Cloud Provider**: AWS / Google Cloud / Azure
- **Compute**: 
  - API: EC2 / Cloud Run / App Service
  - ML Inference: GPU instances (T4 / V100)
  - Serverless option: AWS Lambda + GPU
- **Storage**: S3 / Cloud Storage / Blob Storage
- **Database**: PostgreSQL (metadata) + Redis (caching)
- **CDN**: CloudFront / Cloud CDN (model distribution)

**DevOps**
- **Containerization**: Docker
- **Orchestration**: Kubernetes (production) / Docker Compose (dev)
- **CI/CD**: GitHub Actions / GitLab CI
- **Monitoring**: Prometheus + Grafana / CloudWatch

---

## 📋 Prerequisites

### For Development

**Mobile Development**
- Node.js 18+ and npm/yarn
- React Native CLI
- Xcode 15+ (for iOS development) - macOS only
- Android Studio (for Android development)
- CocoaPods (iOS dependency manager)

**Backend Development**
- Python 3.10+
- pip and virtualenv
- Docker and Docker Compose
- GPU access for ML training (local or cloud)

**AI/ML**
- Basic understanding of computer vision
- Familiarity with PyTorch or TensorFlow
- Understanding of pose estimation and depth mapping concepts

---

## 🚀 Quick Start (Coming in Phase 1)

```bash
# Clone repository
git clone https://github.com/yourusername/aingle.git
cd aingle

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python download_models.py  # Download pre-trained models
uvicorn main:app --reload

# Mobile app setup
cd ../mobile
npm install
npx pod-install  # iOS only

# Run on iOS
npm run ios

# Run on Android
npm run android
```

---

## 🧪 Development Phases

### Phase 1: Foundation (Weeks 1-3)
- Project setup and basic infrastructure
- Backend API skeleton
- Mobile app scaffold with camera access
- Basic reference photo upload/display

### Phase 2: AI Integration (Weeks 4-6)
- Integrate pose estimation models
- Implement depth estimation
- Build composition analysis engine
- Create metadata extraction pipeline

### Phase 3: AR Core (Weeks 7-9)
- ARKit/ARCore integration
- Ghost overlay rendering
- Basic guidance arrows
- Real-time pose matching

### Phase 4: Smart Guidance (Weeks 10-12)
- Advanced composition matching
- Multi-person pose support
- Distance and angle calculation
- Feedback scoring system

### Phase 5: Polish & Launch (Weeks 13-16)
- UI/UX refinement
- Performance optimization
- Beta testing
- App store deployment

See [ROADMAP.md](./ROADMAP.md) for detailed week-by-week tasks.

---

## 🎯 Success Metrics

**User Experience**
- Time to match composition: < 30 seconds
- AR overlay frame rate: 30+ FPS
- Reference photo analysis: < 5 seconds

**Technical Performance**
- On-device inference latency: < 33ms (30 FPS)
- Backend API response time: < 500ms
- App size: < 100MB (iOS/Android)

**Business Metrics**
- User retention (Day 7): > 40%
- Successful photo recreations: > 70% accuracy
- User satisfaction score: > 4.5/5

---

## 📱 MVP Feature List

**Must Have (v1.0)**
- ✅ Upload reference photo from gallery
- ✅ Single-person pose detection and guidance
- ✅ Basic ghost overlay
- ✅ Camera movement arrows (up/down/left/right)
- ✅ Distance guidance (closer/farther)
- ✅ Composition alignment score

**Nice to Have (v1.1+)**
- Multi-person pose support
- Object placement guidance (for still life)
- Portrait vs landscape auto-detection
- Save and share recreated photos
- Community gallery of reference photos
- Advanced lighting guidance

**Future Ideas (v2.0+)**
- AI-generated reference suggestions
- Video mode for dynamic shots
- Professional photographer tips
- Integration with stock photo sites
- Social features (challenges, competitions)

---

## 🤝 Contributing

This is currently a solo/team project in development. Contribution guidelines will be added once the MVP is complete.

---

## 📄 License

[To be determined - likely MIT or Apache 2.0]

---

## 📞 Contact

**Project Lead**: [Your Name]  
**Email**: [your.email@example.com]  
**Project Status**: 🚧 In Development (Pre-MVP)

---

## 🙏 Acknowledgments

This project builds upon the incredible work of:
- **MediaPipe** (Google) - Pose estimation
- **MiDaS** (Intel ISL) - Depth estimation
- **OpenPose** (CMU) - Pose detection research
- **ARKit** (Apple) - iOS augmented reality
- **ARCore** (Google) - Android augmented reality

---

**Built with ❤️ for photographers of all skill levels**

