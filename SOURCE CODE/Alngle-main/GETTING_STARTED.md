# Getting Started with AIngle Development

**Quick Start Guide - Complete This Checklist to Begin Development**

---

## ✅ Pre-Development Checklist

### 1. Development Environment Setup

#### macOS (Recommended for iOS + Android)
```bash
# Install Homebrew (if not already installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Node.js (v18+)
brew install node

# Verify installation
node --version  # Should be 18.x or higher
npm --version   # Should be 9.x or higher

# Install Watchman (for React Native)
brew install watchman

# Install CocoaPods (for iOS dependencies)
sudo gem install cocoapods

# Install Python 3.10+
brew install python@3.10

# Verify Python
python3 --version  # Should be 3.10 or higher
```

#### Install Xcode (iOS Development)
1. Download Xcode 15+ from Mac App Store
2. Open Xcode and install additional components
3. Install Xcode Command Line Tools:
   ```bash
   xcode-select --install
   ```
4. Accept Xcode license:
   ```bash
   sudo xcodebuild -license accept
   ```

#### Install Android Studio (Android Development)
1. Download from: https://developer.android.com/studio
2. Install Android Studio
3. During setup, install:
   - Android SDK
   - Android SDK Platform
   - Android Virtual Device
4. Add to your `~/.zshrc` or `~/.bash_profile`:
   ```bash
   export ANDROID_HOME=$HOME/Library/Android/sdk
   export PATH=$PATH:$ANDROID_HOME/emulator
   export PATH=$PATH:$ANDROID_HOME/tools
   export PATH=$PATH:$ANDROID_HOME/tools/bin
   export PATH=$PATH:$ANDROID_HOME/platform-tools
   ```
5. Reload shell: `source ~/.zshrc`

---

## 🏁 Week 1: Project Initialization

### Step 1: Create Project Structure

```bash
cd ~/AIngle  # Or wherever you created the project

# Create directory structure
mkdir -p backend/app/{api,models,services,utils}
mkdir -p backend/tests
mkdir -p mobile/src/{components,screens,services,utils}
mkdir -p docs
mkdir -p .github/workflows

# Initialize Git (if not already done)
git init
```

### Step 2: Backend Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows

# Create requirements.txt
cat > requirements.txt << 'EOF'
# Web Framework
fastapi==0.104.1
uvicorn[standard]==0.24.0
python-multipart==0.0.6

# Database
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
alembic==1.12.1

# Redis
redis==5.0.1

# Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-dotenv==1.0.0

# AI/ML Libraries
torch==2.1.0
torchvision==0.16.0
opencv-python==4.8.1.78
Pillow==10.1.0
mediapipe==0.10.8
timm==0.9.12

# Utilities
pydantic==2.5.0
pydantic-settings==2.1.0
python-dateutil==2.8.2
requests==2.31.0

# Development
pytest==7.4.3
pytest-asyncio==0.21.1
black==23.11.0
flake8==6.1.0
EOF

# Install dependencies
pip install -r requirements.txt

# Create basic FastAPI app
cat > app/main.py << 'EOF'
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AIngle API", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify mobile app URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to AIngle API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
EOF

# Test the backend
python app/main.py
# Open browser to http://localhost:8000/health
# You should see: {"status": "healthy", "version": "1.0.0"}
```

**✅ Verification**: Backend should be running and accessible at `http://localhost:8000`

---

### Step 3: Mobile App Setup

Open a **new terminal** window (keep backend running):

```bash
cd ~/AIngle  # Navigate to project root

# Initialize React Native app
npx react-native@latest init AIngleMobile --directory mobile

cd mobile

# Install core dependencies
npm install --save \
  @react-navigation/native \
  @react-navigation/stack \
  @react-navigation/bottom-tabs \
  react-native-screens \
  react-native-safe-area-context \
  react-native-gesture-handler \
  react-native-reanimated \
  axios \
  react-native-paper \
  react-native-vector-icons

# Install vision camera
npm install react-native-vision-camera

# Install image picker
npm install react-native-image-picker

# iOS: Install CocoaPods dependencies
cd ios
pod install
cd ..

# Update App.tsx to test API connection
cat > App.tsx << 'EOF'
import React, { useEffect, useState } from 'react';
import {
  SafeAreaView,
  StatusBar,
  Text,
  View,
  StyleSheet,
  ActivityIndicator,
} from 'react-native';
import axios from 'axios';

const API_URL = 'http://localhost:8000';  // Use 10.0.2.2:8000 for Android emulator

function App(): React.JSX.Element {
  const [apiStatus, setApiStatus] = useState<string>('Checking...');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    checkBackend();
  }, []);

  const checkBackend = async () => {
    try {
      const response = await axios.get(`${API_URL}/health`);
      setApiStatus(`✅ Connected! ${response.data.status}`);
    } catch (error) {
      setApiStatus('❌ Backend not reachable');
    } finally {
      setLoading(false);
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="dark-content" />
      <View style={styles.content}>
        <Text style={styles.title}>AIngle</Text>
        <Text style={styles.subtitle}>AI-Powered AR Photo Assistant</Text>
        {loading ? (
          <ActivityIndicator size="large" color="#007AFF" />
        ) : (
          <Text style={styles.status}>{apiStatus}</Text>
        )}
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FFFFFF',
  },
  content: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    padding: 20,
  },
  title: {
    fontSize: 48,
    fontWeight: 'bold',
    color: '#007AFF',
    marginBottom: 10,
  },
  subtitle: {
    fontSize: 16,
    color: '#666',
    marginBottom: 40,
    textAlign: 'center',
  },
  status: {
    fontSize: 18,
    marginTop: 20,
  },
});

export default App;
EOF
```

#### Configure iOS Permissions

```bash
# Add camera permissions to Info.plist
cd ios/AIngleMobile  # Adjust if your app has a different name

# Add these entries to Info.plist (before </dict>)
cat >> Info.plist << 'EOF'
	<key>NSCameraUsageDescription</key>
	<string>AIngle needs camera access to provide AR guidance for photo composition</string>
	<key>NSPhotoLibraryUsageDescription</key>
	<string>AIngle needs photo library access to select reference photos</string>
	<key>NSPhotoLibraryAddUsageDescription</key>
	<string>AIngle needs permission to save recreated photos to your library</string>
EOF

cd ../..  # Back to mobile directory
```

#### Configure Android Permissions

```bash
# Edit android/app/src/main/AndroidManifest.xml
# Add these permissions before <application>:

cat > temp_permissions.txt << 'EOF'
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.INTERNET" />
EOF

# You'll need to manually add these to AndroidManifest.xml
echo "⚠️  Manually add the permissions from temp_permissions.txt to android/app/src/main/AndroidManifest.xml"
```

#### Run the Mobile App

```bash
# Make sure backend is still running in another terminal

# iOS
npm run ios
# Or open ios/AIngleMobile.xcworkspace in Xcode and press Run

# Android
npm run android
# Make sure you have an emulator running or device connected
```

**✅ Verification**: 
- Mobile app should launch
- Should show "AIngle" title
- Should show "✅ Connected!" if backend is running
- If on Android emulator and backend is on same machine, change API_URL to `http://10.0.2.2:8000`

---

### Step 4: Docker Setup (Optional but Recommended)

```bash
cd ~/AIngle/backend

# Create Dockerfile
cat > Dockerfile << 'EOF'
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF

# Create docker-compose.yml
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  backend:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/aingle
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./app:/app/app
      - ./uploads:/app/uploads

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=aingle
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
EOF

# Test Docker setup
docker-compose up --build

# In another terminal, test:
curl http://localhost:8000/health
```

**✅ Verification**: Docker containers should be running and backend accessible

---

## 📝 Week 1 Deliverables Checklist

- [ ] Development environment set up (Node.js, Python, Xcode/Android Studio)
- [ ] Backend FastAPI server running successfully
- [ ] Mobile React Native app running on iOS simulator
- [ ] Mobile React Native app running on Android emulator (optional)
- [ ] Mobile app can connect to backend API
- [ ] Docker setup complete (optional)
- [ ] Git repository initialized with proper `.gitignore`

---

## 🐛 Common Issues & Solutions

### Issue: "Command not found" errors
**Solution**: Make sure you've added necessary paths to your shell profile and reloaded:
```bash
source ~/.zshrc  # or ~/.bash_profile
```

### Issue: React Native build fails on iOS
**Solution**: 
```bash
cd ios
rm -rf Pods Podfile.lock
pod install --repo-update
cd ..
npm run ios
```

### Issue: Android emulator won't start
**Solution**:
1. Open Android Studio
2. Go to Tools → Device Manager
3. Create a new Virtual Device
4. Choose Pixel 5 with API 33+

### Issue: Backend can't connect to PostgreSQL
**Solution**: Make sure Docker containers are running:
```bash
docker-compose ps
# All services should show "Up"
```

### Issue: Mobile app shows "Network request failed"
**Solution**:
- iOS: Use `http://localhost:8000`
- Android emulator: Use `http://10.0.2.2:8000`
- Physical device: Use your computer's local IP (e.g., `http://192.168.1.5:8000`)

---

## 📚 Helpful Resources

### Learning Resources
- **FastAPI**: https://fastapi.tiangolo.com/tutorial/
- **React Native**: https://reactnative.dev/docs/getting-started
- **ARKit**: https://developer.apple.com/documentation/arkit/
- **ARCore**: https://developers.google.com/ar
- **MediaPipe**: https://google.github.io/mediapipe/

### Code Examples
- **MediaPipe Pose**: https://google.github.io/mediapipe/solutions/pose.html
- **React Native AR**: https://github.com/ViroMedia/viro
- **FastAPI + ML**: https://github.com/tiangolo/fastapi/tree/master/docs_src

### Communities
- **React Native Discord**: https://discord.com/invite/reactnative
- **FastAPI Discord**: https://discord.gg/VQjSZaeJmf
- **r/reactnative**: https://reddit.com/r/reactnative
- **r/learnmachinelearning**: https://reddit.com/r/learnmachinelearning

---

## 🚀 What's Next?

After completing Week 1 setup:

1. **Week 2**: Start building the database models and photo upload API
2. **Week 3**: Build the mobile UI screens and camera integration
3. **Week 4**: Integrate first AI model (pose estimation)

Refer to [ROADMAP.md](./ROADMAP.md) for detailed week-by-week tasks.

---

## 💡 Pro Tips

1. **Use Git from the start**: Commit often, use meaningful commit messages
   ```bash
   git add .
   git commit -m "feat: initial backend setup with FastAPI"
   ```

2. **Test on real devices**: AR features won't work properly on simulators/emulators

3. **Start simple**: Get basic functionality working before adding complexity

4. **Document as you go**: Add comments to complex code sections

5. **Monitor performance early**: Use profiling tools from the beginning

6. **Join communities**: Ask questions in Discord/Reddit when stuck

---

**Ready to build something amazing? Let's go! 🎉**

If you encounter any issues not covered here, check the [ROADMAP.md](./ROADMAP.md) for more details or create an issue in the project repository.

