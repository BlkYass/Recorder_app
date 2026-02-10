# Screen Recorder - Setup & Deployment Guide

## 🚀 Quick Start (3 Steps)

### 1. Install FFmpeg (No Admin Needed)
- Download: https://www.gyan.dev/ffmpeg/builds/
- Get `ffmpeg-release-essentials.zip`
- Extract to: `C:\ffmpeg\`
- Add `C:\ffmpeg\bin` to your PATH

### 2. Enable Audio Devices
- Right-click speaker icon → Sounds
- Recording tab
- Right-click → Show Disabled Devices
- Enable "Stereo Mix" (for system audio)
- Enable your Microphone

### 3. Run the Recorder
```bash
python screen_recorder.py
```

---

## 📋 How to Use

### First Time Setup:
1. Click **"Scan Monitors"** - detects all your monitors
2. Click **"Scan Audio Devices"** - finds microphone and system audio
3. You're ready to record!

### Recording:
1. **Choose what to record:**
   - Full Desktop (all 3 monitors)
   - Specific Monitor (select from list)
   - Specific Window (select application)

2. **Choose audio:**
   - ☑ System Audio (browser, apps, music)
   - ☑ Microphone (your voice)
   - ☑ Both (mixed automatically!)

3. **Set quality:**
   - Low = smaller files
   - Medium = balanced (recommended)
   - High = best quality

4. Click **START** → Click **STOP** when done

### Output:
- Files saved in same folder as script
- Named: `recording_YYYYMMDD_HHMMSS.mp4`
- Compatible with VLC, YouTube, etc.

---

## 📦 Deploy as Standalone App

### Option 1: PyInstaller (Single .exe file)

**Install PyInstaller:**
```bash
pip install pyinstaller
```

**Create executable:**
```bash
pyinstaller --onefile --windowed --name "ScreenRecorder" screen_recorder.py
```

**Result:**
- Creates `dist/ScreenRecorder.exe`
- Single file, no Python needed!
- ~10-15 MB file size

### Option 2: Auto-py-to-exe (GUI tool)

**Install:**
```bash
pip install auto-py-to-exe
```

**Run:**
```bash
auto-py-to-exe
```

**Settings:**
- Script Location: `screen_recorder.py`
- One File: Yes
- Console Window: No (Window Based)
- Click "Convert .py to .exe"

### Option 3: cx_Freeze

**Install:**
```bash
pip install cx_Freeze
```

**Create `setup.py`:**
```python
from cx_Freeze import setup, Executable

setup(
    name="ScreenRecorder",
    version="1.0",
    description="Simple Screen Recorder",
    executables=[Executable("screen_recorder.py", base="Win32GUI")]
)
```

**Build:**
```bash
python setup.py build
```

---

## 📁 Distribution Package

Create a folder with:
```
ScreenRecorder/
├── screen_recorder.exe    (or .py)
├── ffmpeg.exe            (copy from ffmpeg/bin)
├── README.txt
└── INSTALL.txt
```

### README.txt:
```
Screen Recorder - Like Screenity
================================

Quick Start:
1. First time: Enable audio devices (see INSTALL.txt)
2. Run ScreenRecorder.exe
3. Click "Scan Monitors" and "Scan Audio Devices"
4. Select what to record
5. Click START!

Recordings are saved in the same folder as MP4 files.
```

### INSTALL.txt:
```
First Time Setup
================

ENABLE AUDIO RECORDING:
1. Right-click speaker icon in taskbar
2. Click "Sounds"
3. Go to "Recording" tab
4. Right-click in empty area → "Show Disabled Devices"
5. Find "Stereo Mix" → Right-click → Enable
6. Find your Microphone → Right-click → Enable

That's it! Now run the recorder.
```

---

## 🔧 Troubleshooting

### "FFmpeg not found"
- Make sure `ffmpeg.exe` is in same folder as recorder
- Or in your PATH

### "No audio devices"
- Run: Right-click speaker → Sounds → Recording tab
- Enable Stereo Mix and Microphone
- Click "Scan Audio Devices" again

### "VLC can't play file"
- This shouldn't happen - we use `-pix_fmt yuv420p`
- If it does, try updating VLC

### "Recording is laggy"
- Lower FPS (set to 15 or 20)
- Use "Low" quality setting
- Close other applications

---

## 🎯 Features

✅ **Screen Recording:**
- Full desktop (all monitors)
- Specific monitor selection
- Window capture

✅ **Audio Recording:**
- System audio (Stereo Mix)
- Microphone
- Both mixed together

✅ **Quality Control:**
- 3 quality presets
- 30 FPS recording
- VLC-compatible output

✅ **Simple UI:**
- Easy scan buttons
- Clear status indicator
- Real-time timer

---

## 💡 Tips for Best Results

**For Tutorials:**
- Use "Specific Window" mode
- Enable both System Audio + Microphone
- Use "High" quality

**For Gameplay:**
- Use "Full Desktop" or "Specific Monitor"
- Enable System Audio only
- Use "Medium" quality

**For Quick Demos:**
- Use "Specific Window"
- No audio needed
- Use "Low" quality

---

## 📊 Technical Details

**Video Codec:** H.264 (libx264)
**Audio Codec:** AAC, 192 kbps
**Container:** MP4
**Pixel Format:** yuv420p (universal compatibility)
**Frame Rate:** 30 FPS

**Quality Settings:**
- Low: CRF 28, ultrafast preset
- Medium: CRF 23, ultrafast preset  
- High: CRF 18, ultrafast preset

---

## 🚢 Ready to Deploy!

The recorder is:
- ✅ Simple and clean
- ✅ Works like Screenity
- ✅ Easy to use
- ✅ Can be packaged as .exe
- ✅ No admin rights needed (after FFmpeg setup)

Just test it, then use PyInstaller to create your standalone app!
