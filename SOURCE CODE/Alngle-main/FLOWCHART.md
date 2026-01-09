# AIngle - System Flowcharts

This document contains visual flowcharts for the AIngle system architecture and workflows.

**Note:** GitHub will automatically render these Mermaid diagrams. If viewing locally, use a Mermaid-compatible viewer or the [Mermaid Live Editor](https://mermaid.live/).

---

## Table of Contents

1. [Overall User Flow](#1-overall-user-flow)
2. [System Architecture](#2-system-architecture)
3. [Reference Photo Analysis Pipeline](#3-reference-photo-analysis-pipeline)
4. [Real-Time AR Guidance Flow](#4-real-time-ar-guidance-flow)
5. [Pose Comparison Algorithm](#5-pose-comparison-algorithm)
6. [Development Workflow](#6-development-workflow)

---

## 1. Overall User Flow

**End-to-end user journey from opening the app to taking a perfect photo**

```mermaid
flowchart TD
    Start([User Opens AIngle App]) --> Home[Home Screen]
    Home --> Choice{What does user want?}
    
    Choice -->|New Photo| Upload[Select Reference Photo]
    Choice -->|Use Previous| Gallery[View Saved References]
    
    Upload --> ValidateImg{Image Valid?}
    ValidateImg -->|No| Error1[Show Error Message]
    Error1 --> Upload
    ValidateImg -->|Yes| ShowPreview[Show Photo Preview]
    
    ShowPreview --> Confirm{Confirm Upload?}
    Confirm -->|No| Upload
    Confirm -->|Yes| UploadToServer[Upload to Backend]
    
    UploadToServer --> Processing[AI Analysis in Progress]
    Processing --> AnalysisComplete{Analysis Success?}
    
    AnalysisComplete -->|Failed| Error2[Show Error + Retry]
    Error2 --> Upload
    AnalysisComplete -->|Success| SaveMetadata[Save Composition Profile]
    
    Gallery --> SelectRef[Select Reference Photo]
    SelectRef --> SaveMetadata
    
    SaveMetadata --> LaunchAR[Launch AR Camera]
    LaunchAR --> ARInit{AR Initialize OK?}
    
    ARInit -->|Failed| ARError[Show Error Message]
    ARError --> LaunchAR
    ARInit -->|Success| ARView[AR View Active]
    
    ARView --> DetectPose[Real-time Pose Detection]
    DetectPose --> RenderOverlay[Render Ghost Overlay + Arrows]
    RenderOverlay --> CalcScore[Calculate Alignment Score]
    
    CalcScore --> CheckScore{Score > 85%?}
    CheckScore -->|No| ShowGuidance[Show Movement Guidance]
    ShowGuidance --> DetectPose
    
    CheckScore -->|Yes| Haptic[Trigger Haptic Feedback]
    Haptic --> UserAction{User Action?}
    
    UserAction -->|Keep Adjusting| DetectPose
    UserAction -->|Capture Photo| TakePhoto[Capture Photo]
    UserAction -->|Exit| ExitAR[Exit AR Mode]
    
    TakePhoto --> SavePhoto[Save to Gallery]
    SavePhoto --> ShowResult[Show Before/After Comparison]
    ShowResult --> ResultAction{User Action?}
    
    ResultAction -->|Retake| LaunchAR
    ResultAction -->|Share| Share[Share Photo]
    ResultAction -->|Done| Home
    
    ExitAR --> Home
    Share --> Home
    
    style Start fill:#4CAF50,color:#fff
    style TakePhoto fill:#2196F3,color:#fff
    style SavePhoto fill:#FF9800,color:#fff
    style Processing fill:#9C27B0,color:#fff
    style ARView fill:#00BCD4,color:#fff
```

---

## 2. System Architecture

**High-level component interaction diagram**

```mermaid
flowchart TB
    subgraph Mobile["Mobile App (React Native)"]
        UI[UI Layer<br/>Screens & Components]
        AR[AR Engine<br/>ARKit/ARCore]
        ML[On-Device ML<br/>MediaPipe Lite]
        Camera[Camera Module<br/>Vision Camera]
        Storage[Local Storage<br/>AsyncStorage]
    end
    
    subgraph Backend["Cloud Backend"]
        API[API Gateway<br/>FastAPI]
        Auth[Authentication<br/>JWT]
        
        subgraph AI["AI Services"]
            Pose[Pose Estimation<br/>MediaPipe]
            Depth[Depth Estimation<br/>MiDaS]
            Comp[Composition Analysis<br/>Custom Engine]
        end
        
        DB[(PostgreSQL<br/>Metadata)]
        Cache[(Redis<br/>Cache)]
        S3[Object Storage<br/>S3/Cloud Storage]
    end
    
    User([User]) --> UI
    
    UI -->|Upload Photo| API
    UI -->|Fetch Analysis| API
    UI -->|Save Settings| Storage
    
    API --> Auth
    Auth -->|Validated| AI
    
    AI --> Pose
    AI --> Depth
    AI --> Comp
    
    Pose --> DB
    Depth --> S3
    Comp --> DB
    
    API --> Cache
    Cache -.Fast Lookup.-> API
    
    DB -.Metadata.-> API
    S3 -.Images.-> API
    
    API -->|Analysis Results| UI
    UI -->|Start AR| AR
    
    AR --> Camera
    Camera -->|Frame| ML
    ML -->|Keypoints| AR
    
    AR -->|Render| User
    
    style User fill:#4CAF50,color:#fff
    style UI fill:#2196F3,color:#fff
    style AR fill:#FF9800,color:#fff
    style API fill:#9C27B0,color:#fff
    style AI fill:#F44336,color:#fff
    style DB fill:#607D8B,color:#fff
```

---

## 3. Reference Photo Analysis Pipeline

**Backend AI processing workflow**

```mermaid
flowchart LR
    Input[Reference Photo Upload] --> Validate{Valid Image?}
    
    Validate -->|No| Reject[Return 400 Error]
    Validate -->|Yes| Store[Store in S3]
    
    Store --> CreateRecord[Create DB Record]
    CreateRecord --> Queue[Add to Processing Queue]
    
    Queue --> Parallel{Parallel Processing}
    
    Parallel --> P1[Pose Estimation]
    Parallel --> P2[Depth Estimation]
    Parallel --> P3[EXIF Extraction]
    
    P1 --> PoseResult[Extract 33 Keypoints]
    P2 --> DepthResult[Generate Depth Map]
    P3 --> ExifResult[Camera Parameters]
    
    PoseResult --> Normalize1[Normalize Coordinates]
    DepthResult --> Normalize2[Normalize Depth Values]
    ExifResult --> Normalize3[Calculate FOV]
    
    Normalize1 --> Merge[Merge All Data]
    Normalize2 --> Merge
    Normalize3 --> Merge
    
    Merge --> Analyze[Composition Analysis]
    
    Analyze --> A1[Subject Position]
    Analyze --> A2[Camera Angle]
    Analyze --> A3[Distance Estimation]
    Analyze --> A4[Rule of Thirds]
    
    A1 --> Combine[Combine Analysis]
    A2 --> Combine
    A3 --> Combine
    A4 --> Combine
    
    Combine --> SaveProfile[Save Composition Profile]
    SaveProfile --> CacheResult[Cache in Redis]
    CacheResult --> Notify[Notify Mobile App]
    
    Notify --> Success[Return Success + Profile ID]
    
    style Input fill:#4CAF50,color:#fff
    style Parallel fill:#FF9800,color:#fff
    style Analyze fill:#2196F3,color:#fff
    style Success fill:#8BC34A,color:#fff
    style Reject fill:#F44336,color:#fff
```

---

## 4. Real-Time AR Guidance Flow

**Mobile app AR processing loop**

```mermaid
flowchart TD
    Start([AR Session Start]) --> Init[Initialize AR Session]
    Init --> LoadTarget[Load Target Composition]
    LoadTarget --> CheckLoad{Load Success?}
    
    CheckLoad -->|Failed| ShowError[Show Error Message]
    ShowError --> Exit([Exit AR])
    
    CheckLoad -->|Success| StartCamera[Start Camera Feed]
    StartCamera --> FrameLoop[Camera Frame Available]
    
    FrameLoop --> Skip{Skip Frame?<br/>Every 2nd frame}
    Skip -->|Yes| FrameLoop
    Skip -->|No| RunML[Run On-Device ML]
    
    RunML --> DetectPose[Detect Current Pose]
    DetectPose --> PoseFound{Person Detected?}
    
    PoseFound -->|No| ShowMessage1[Show: Position person in frame]
    ShowMessage1 --> Render1[Render AR Without Ghost]
    Render1 --> FrameLoop
    
    PoseFound -->|Yes| ComparePose[Compare with Target Pose]
    ComparePose --> CalcDeltas[Calculate Position Deltas]
    
    CalcDeltas --> D1[Horizontal Delta]
    CalcDeltas --> D2[Vertical Delta]
    CalcDeltas --> D3[Distance Delta]
    CalcDeltas --> D4[Angle Delta]
    
    D1 --> Combine[Combine Deltas]
    D2 --> Combine
    D3 --> Combine
    D4 --> Combine
    
    Combine --> CalcScore[Calculate Alignment Score]
    CalcScore --> UpdateUI[Update Score Display]
    
    UpdateUI --> RenderGhost[Render Ghost Overlay]
    RenderGhost --> RenderArrows[Render Guidance Arrows]
    RenderArrows --> RenderGrid[Render Composition Grid]
    
    RenderGrid --> CheckScore{Score >= 85%?}
    
    CheckScore -->|No| NoFeedback[Continue Guidance]
    NoFeedback --> FrameLoop
    
    CheckScore -->|Yes| FirstTime{First time at 85%?}
    FirstTime -->|Yes| TriggerHaptic[Trigger Haptic Feedback]
    TriggerHaptic --> MarkFlag[Set haptic_triggered flag]
    MarkFlag --> CheckHighScore{Score >= 95%?}
    
    FirstTime -->|No| CheckHighScore
    
    CheckHighScore -->|No| ShowGood[Show: Good alignment]
    ShowGood --> FrameLoop
    
    CheckHighScore -->|Yes| ShowPerfect[Show: Perfect! Ready to capture]
    ShowPerfect --> StrongHaptic[Strong Haptic Pulse]
    StrongHaptic --> FrameLoop
    
    FrameLoop --> UserCapture{User Pressed Capture?}
    UserCapture -->|No| FrameLoop
    UserCapture -->|Yes| Capture[Capture Photo]
    Capture --> End([End AR Session])
    
    style Start fill:#4CAF50,color:#fff
    style RunML fill:#FF9800,color:#fff
    style CalcScore fill:#2196F3,color:#fff
    style TriggerHaptic fill:#9C27B0,color:#fff
    style Capture fill:#F44336,color:#fff
    style End fill:#4CAF50,color:#fff
```

---

## 5. Pose Comparison Algorithm

**How we match current pose with target pose**

```mermaid
flowchart TD
    Start([Input: Current & Target Poses]) --> Validate{Both Poses Valid?}
    
    Validate -->|No| ReturnZero[Return Score: 0]
    Validate -->|Yes| Normalize[Normalize Both Poses]
    
    Normalize --> N1[Center at Hip Midpoint]
    Normalize --> N2[Scale to Same Height]
    Normalize --> N3[Rotate to Same Orientation]
    
    N1 --> Compare[Compare Keypoints]
    N2 --> Compare
    N3 --> Compare
    
    Compare --> C1[Calculate Joint Angles]
    Compare --> C2[Calculate Distances]
    Compare --> C3[Calculate Visibility Match]
    
    C1 --> A1[Left Elbow Angle]
    C1 --> A2[Right Elbow Angle]
    C1 --> A3[Left Knee Angle]
    C1 --> A4[Right Knee Angle]
    C1 --> A5[Torso Tilt Angle]
    C1 --> A6[Head Tilt Angle]
    
    A1 --> AngleDiff[Calculate Angle Differences]
    A2 --> AngleDiff
    A3 --> AngleDiff
    A4 --> AngleDiff
    A5 --> AngleDiff
    A6 --> AngleDiff
    
    AngleDiff --> AngleScore[Angle Similarity Score]
    AngleScore --> W1[Weight: 40%]
    
    C2 --> D1[Shoulder Width Ratio]
    C2 --> D2[Arm Extension Ratio]
    C2 --> D3[Leg Spread Ratio]
    
    D1 --> DistScore[Distance Similarity Score]
    D2 --> DistScore
    D3 --> DistScore
    
    DistScore --> W2[Weight: 30%]
    
    C3 --> V1[Visible Keypoints Match]
    V1 --> VisScore[Visibility Score]
    VisScore --> W3[Weight: 10%]
    
    W1 --> WeightedAvg[Weighted Average]
    W2 --> WeightedAvg
    W3 --> WeightedAvg
    
    Compare --> PositionCheck[Check Subject Position]
    PositionCheck --> Pos1[Horizontal Alignment]
    PositionCheck --> Pos2[Vertical Alignment]
    PositionCheck --> Pos3[Size Match]
    
    Pos1 --> PosScore[Position Score]
    Pos2 --> PosScore
    Pos3 --> PosScore
    
    PosScore --> W4[Weight: 20%]
    W4 --> WeightedAvg
    
    WeightedAvg --> FinalScore[Final Alignment Score 0-100]
    
    FinalScore --> Breakdown[Return Score + Breakdown]
    Breakdown --> End([Output: Score Object])
    
    ReturnZero --> End
    
    style Start fill:#4CAF50,color:#fff
    style Compare fill:#FF9800,color:#fff
    style AngleScore fill:#2196F3,color:#fff
    style DistScore fill:#9C27B0,color:#fff
    style FinalScore fill:#F44336,color:#fff
    style End fill:#4CAF50,color:#fff
```

---

## 6. Development Workflow

**Week-by-week development process**

```mermaid
flowchart TB
    Start([Week 0: Planning]) --> W1_3[Phase 1: Foundation<br/>Weeks 1-3]
    
    W1_3 --> W1[Week 1: Setup]
    W1 --> W1A[Backend: FastAPI + Docker]
    W1 --> W1B[Mobile: React Native init]
    W1 --> W1C[Database: PostgreSQL + Redis]
    
    W1A --> W2[Week 2: Basic API]
    W1B --> W2
    W1C --> W2
    
    W2 --> W2A[Photo Upload Endpoint]
    W2 --> W2B[Database Models]
    W2 --> W2C[Authentication]
    
    W2A --> W3[Week 3: Mobile UI]
    W2B --> W3
    W2C --> W3
    
    W3 --> W3A[Photo Picker]
    W3 --> W3B[Camera Preview]
    W3 --> W3C[API Integration]
    
    W3A --> Phase1Done{Phase 1 Complete?}
    W3B --> Phase1Done
    W3C --> Phase1Done
    
    Phase1Done -->|No| Debug1[Debug & Fix]
    Debug1 --> W1_3
    Phase1Done -->|Yes| W4_6[Phase 2: AI Integration<br/>Weeks 4-6]
    
    W4_6 --> W4[Week 4: Pose Detection]
    W4 --> W4A[MediaPipe Integration]
    W4 --> W4B[Pose API Endpoint]
    
    W4A --> W5[Week 5: Depth + Camera]
    W4B --> W5
    
    W5 --> W5A[MiDaS Depth Model]
    W5 --> W5B[EXIF Extraction]
    
    W5A --> W6[Week 6: Composition]
    W5B --> W6
    
    W6 --> W6A[Analysis Engine]
    W6 --> W6B[Full Pipeline]
    
    W6A --> Phase2Done{Phase 2 Complete?}
    W6B --> Phase2Done
    
    Phase2Done -->|No| Debug2[Debug & Fix]
    Debug2 --> W4_6
    Phase2Done -->|Yes| W7_9[Phase 3: AR Core<br/>Weeks 7-9]
    
    W7_9 --> W7[Week 7: AR Setup]
    W7 --> W7A[ARKit Integration]
    W7 --> W7B[ARCore Integration]
    
    W7A --> W8[Week 8: Ghost Overlay]
    W7B --> W8
    
    W8 --> W8A[3D Model Creation]
    W8 --> W8B[Pose Mapping]
    
    W8A --> W9[Week 9: Guidance UI]
    W8B --> W9
    
    W9 --> W9A[Arrows & Indicators]
    W9 --> W9B[Distance Feedback]
    
    W9A --> Phase3Done{Phase 3 Complete?}
    W9B --> Phase3Done
    
    Phase3Done -->|No| Debug3[Debug & Fix]
    Debug3 --> W7_9
    Phase3Done -->|Yes| W10_12[Phase 4: Smart Guidance<br/>Weeks 10-12]
    
    W10_12 --> W10[Week 10: On-Device ML]
    W10 --> W10A[Model Conversion]
    W10 --> W10B[Real-time Inference]
    
    W10A --> W11[Week 11: Pose Matching]
    W10B --> W11
    
    W11 --> W11A[Comparison Algorithm]
    W11 --> W11B[Scoring System]
    
    W11A --> W12[Week 12: Feedback]
    W11B --> W12
    
    W12 --> W12A[Haptic Feedback]
    W12 --> W12B[Multi-person Support]
    
    W12A --> Phase4Done{Phase 4 Complete?}
    W12B --> Phase4Done
    
    Phase4Done -->|No| Debug4[Debug & Fix]
    Debug4 --> W10_12
    Phase4Done -->|Yes| W13_16[Phase 5: Polish & Launch<br/>Weeks 13-16]
    
    W13_16 --> W13[Week 13: UX Polish]
    W13 --> W14[Week 14: Optimization]
    W14 --> W15[Week 15: Testing]
    W15 --> W16[Week 16: Launch]
    
    W16 --> W16A[App Store Submission]
    W16 --> W16B[Backend Deployment]
    W16 --> W16C[Marketing Materials]
    
    W16A --> MVPReady{MVP Approved?}
    W16B --> MVPReady
    W16C --> MVPReady
    
    MVPReady -->|No| FixIssues[Fix Issues]
    FixIssues --> W15
    MVPReady -->|Yes| Launch([🚀 Launch!])
    
    Launch --> PostLaunch[Monitor & Iterate]
    PostLaunch --> V11[Plan v1.1 Features]
    
    style Start fill:#4CAF50,color:#fff
    style W1_3 fill:#2196F3,color:#fff
    style W4_6 fill:#FF9800,color:#fff
    style W7_9 fill:#9C27B0,color:#fff
    style W10_12 fill:#00BCD4,color:#fff
    style W13_16 fill:#F44336,color:#fff
    style Launch fill:#4CAF50,color:#fff
```

---

## 7. Data Flow Sequence

**Detailed sequence of events from photo upload to AR guidance**

```mermaid
sequenceDiagram
    actor User
    participant Mobile as Mobile App
    participant API as Backend API
    participant AI as AI Services
    participant DB as Database
    participant S3 as Storage
    
    Note over User,S3: Phase 1: Reference Photo Upload
    
    User->>Mobile: Select reference photo
    Mobile->>Mobile: Preview photo
    User->>Mobile: Confirm upload
    
    Mobile->>API: POST /photos/upload
    API->>API: Validate image
    API->>S3: Store original image
    S3-->>API: Image URL
    API->>DB: Create photo record
    DB-->>API: Photo ID
    API-->>Mobile: Upload success + Photo ID
    
    Note over User,S3: Phase 2: AI Analysis
    
    Mobile->>API: POST /analysis/full (Photo ID)
    API->>AI: Request pose estimation
    AI->>S3: Fetch image
    S3-->>AI: Image data
    AI->>AI: Run MediaPipe Pose
    AI-->>API: 33 keypoints + confidence
    
    API->>AI: Request depth estimation
    AI->>AI: Run MiDaS
    AI->>S3: Store depth map
    S3-->>AI: Depth map URL
    AI-->>API: Depth data + URL
    
    API->>AI: Request composition analysis
    AI->>AI: Analyze composition
    AI-->>API: Composition metrics
    
    API->>DB: Save composition profile
    DB-->>API: Profile ID
    API-->>Mobile: Analysis complete + Profile
    
    Note over User,S3: Phase 3: AR Guidance
    
    User->>Mobile: Launch AR camera
    Mobile->>Mobile: Initialize AR session
    Mobile->>Mobile: Load composition profile
    
    loop Every frame (30 FPS)
        Mobile->>Mobile: Capture camera frame
        Mobile->>Mobile: Run on-device pose detection
        Mobile->>Mobile: Compare with target pose
        Mobile->>Mobile: Calculate alignment score
        Mobile->>Mobile: Render ghost overlay
        Mobile->>Mobile: Render guidance arrows
        Mobile->>Mobile: Update score display
        
        alt Score >= 85%
            Mobile->>Mobile: Trigger haptic feedback
            Mobile->>User: Vibrate + "Perfect alignment!"
        else Score < 85%
            Mobile->>User: Show guidance arrows
        end
    end
    
    User->>Mobile: Press capture button
    Mobile->>Mobile: Capture photo
    Mobile->>Mobile: Save to gallery
    Mobile->>User: Show before/after comparison
    
    opt User wants to share
        User->>Mobile: Share photo
        Mobile->>User: Open share sheet
    end
```

---

## 8. Error Handling Flow

**How the system handles various error scenarios**

```mermaid
flowchart TD
    Start([User Action]) --> Action{Action Type}
    
    Action -->|Upload Photo| UploadFlow[Upload Flow]
    Action -->|Start AR| ARFlow[AR Flow]
    Action -->|API Call| APIFlow[API Flow]
    
    UploadFlow --> CheckSize{File Size OK?<br/>< 10MB}
    CheckSize -->|No| E1[Error: File too large]
    E1 --> Suggest1[Suggest: Resize or choose another]
    Suggest1 --> Retry1{User Retries?}
    Retry1 -->|Yes| UploadFlow
    Retry1 -->|No| Cancel1([Cancel])
    
    CheckSize -->|Yes| CheckType{Valid Image Type?}
    CheckType -->|No| E2[Error: Invalid file type]
    E2 --> Suggest2[Suggest: Use JPG or PNG]
    Suggest2 --> Retry2{User Retries?}
    Retry2 -->|Yes| UploadFlow
    Retry2 -->|No| Cancel2([Cancel])
    
    CheckType -->|Yes| Upload[Upload to Server]
    Upload --> UploadSuccess{Upload Success?}
    UploadSuccess -->|No| E3[Error: Network failure]
    E3 --> Suggest3[Suggest: Check connection]
    Suggest3 --> Retry3{User Retries?}
    Retry3 -->|Yes| Upload
    Retry3 -->|No| SaveLocal[Save to retry queue]
    SaveLocal --> Cancel3([Cancel])
    
    UploadSuccess -->|Yes| Success1([Success])
    
    ARFlow --> CheckDevice{Device Compatible?}
    CheckDevice -->|No| E4[Error: AR not supported]
    E4 --> Suggest4[Show: Device requirements]
    Suggest4 --> Cancel4([Cancel])
    
    CheckDevice -->|Yes| CheckPermission{Camera Permission?}
    CheckPermission -->|No| E5[Error: Permission denied]
    E5 --> Suggest5[Show: How to enable permission]
    Suggest5 --> OpenSettings[Open Settings]
    OpenSettings --> Retry5{Permission Granted?}
    Retry5 -->|No| Cancel5([Cancel])
    Retry5 -->|Yes| InitAR[Initialize AR]
    
    CheckPermission -->|Yes| InitAR
    InitAR --> ARSuccess{AR Init Success?}
    ARSuccess -->|No| E6[Error: AR initialization failed]
    E6 --> Suggest6[Suggest: Restart app]
    Suggest6 --> Retry6{User Retries?}
    Retry6 -->|Yes| InitAR
    Retry6 -->|No| Cancel6([Cancel])
    
    ARSuccess -->|Yes| ARRunning[AR Session Running]
    ARRunning --> TrackingLost{Tracking Lost?}
    TrackingLost -->|Yes| E7[Warning: Move device slower]
    E7 --> ARRunning
    TrackingLost -->|No| Success2([Success])
    
    APIFlow --> CallAPI[Make API Request]
    CallAPI --> APIResponse{Response Status}
    
    APIResponse -->|200 OK| Success3([Success])
    APIResponse -->|400 Bad Request| E8[Error: Invalid input]
    E8 --> ShowValidation[Show: Validation errors]
    ShowValidation --> Cancel7([Cancel])
    
    APIResponse -->|401 Unauthorized| E9[Error: Not authenticated]
    E9 --> Suggest9[Suggest: Login again]
    Suggest9 --> Login[Redirect to Login]
    
    APIResponse -->|404 Not Found| E10[Error: Resource not found]
    E10 --> Suggest10[Suggest: Try refreshing]
    Suggest10 --> Retry10{User Retries?}
    Retry10 -->|Yes| CallAPI
    Retry10 -->|No| Cancel8([Cancel])
    
    APIResponse -->|500 Server Error| E11[Error: Server error]
    E11 --> Suggest11[Suggest: Try again later]
    Suggest11 --> Retry11{Auto Retry Count < 3?}
    Retry11 -->|Yes| Wait[Wait 2 seconds]
    Wait --> CallAPI
    Retry11 -->|No| ReportError[Log error to Sentry]
    ReportError --> Cancel9([Cancel])
    
    APIResponse -->|Network Error| E12[Error: No connection]
    E12 --> Suggest12[Suggest: Check internet]
    Suggest12 --> Retry12{User Retries?}
    Retry12 -->|Yes| CallAPI
    Retry12 -->|No| Cancel10([Cancel])
    
    style E1 fill:#F44336,color:#fff
    style E2 fill:#F44336,color:#fff
    style E3 fill:#F44336,color:#fff
    style E4 fill:#F44336,color:#fff
    style E5 fill:#F44336,color:#fff
    style E6 fill:#F44336,color:#fff
    style E7 fill:#FF9800,color:#fff
    style E8 fill:#F44336,color:#fff
    style E9 fill:#F44336,color:#fff
    style E10 fill:#F44336,color:#fff
    style E11 fill:#F44336,color:#fff
    style E12 fill:#F44336,color:#fff
    style Success1 fill:#4CAF50,color:#fff
    style Success2 fill:#4CAF50,color:#fff
    style Success3 fill:#4CAF50,color:#fff
```

---

## How to Use These Flowcharts

### For Developers
- **Reference during implementation** - Follow the flows when building features
- **Debug using flows** - Trace where things go wrong
- **Update as needed** - Keep diagrams in sync with actual code

### For Project Managers
- **Understand system complexity** - See all the moving parts
- **Track progress** - Know which flows are implemented
- **Explain to stakeholders** - Visual aids for presentations

### For Designers
- **Design user flows** - See where UX improvements are needed
- **Plan error states** - Know what error messages to design
- **Optimize paths** - Identify steps that can be simplified

---

## Editing These Diagrams

These are **Mermaid diagrams** - text-based and easy to edit!

**To edit:**
1. Copy the code between ` ```mermaid ` and ` ``` `
2. Paste into [Mermaid Live Editor](https://mermaid.live/)
3. Make changes and see real-time preview
4. Copy updated code back to this file

**To learn Mermaid:**
- [Mermaid Documentation](https://mermaid.js.org/)
- [Flowchart Syntax](https://mermaid.js.org/syntax/flowchart.html)
- [Sequence Diagram Syntax](https://mermaid.js.org/syntax/sequenceDiagram.html)

---

**Last Updated**: October 28, 2025  
**Version**: 1.0  
**Maintained by**: AIngle Development Team

---

## Related Documentation

- [README.md](./README.md) - Project overview
- [ROADMAP.md](./ROADMAP.md) - Development timeline
- [TECH_STACK.md](./TECH_STACK.md) - Architecture decisions
- [INDEX.md](./INDEX.md) - Documentation navigation

