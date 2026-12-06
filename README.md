<h1 align="center"> ImageView </h1>

<p align="center">
  <img src="docs/images/icon.png" alt="ImageView Logo" width="128">
</p>

<h3 align="center">The most 🪶 lightweight image viewer available for Windows</h3>

<p align="center">
  <a href="https://github.com/takagen99/ImageView/releases">
    <img src="https://img.shields.io/github/v/release/takagen99/ImageView?style=for-the-badge&label=Latest%20Release" alt="Latest Release">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/github/license/takagen99/ImageView?style=for-the-badge" alt="License">
  </a>
</p>

<p align="center">
  <b>Fast. Native. Private. Minimal.</b>
  <br>
  A lightweight and secure image viewer for Windows, built with native Win32 and modern C++.
  <br>
  Designed to open everything from small PNGs to large RAW and HDR images without unnecessary bloat.
</p>


&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;



# Download

💾 [**Download Portable (.exe)**](https://github.com/takagen99/ImageView/releases) from GitHub Releases. No installer needed.

> ImageView is a fork of [deminimis/minimalimageviewer](https://github.com/deminimis/minimalimageviewer) (GPL-3.0). It adds wheel-based image navigation, per-format file icons and a new app icon.

---

## Highlights

- ✅ Native Win32 application  
- ✅ No telemetry  
- ✅ No external runtime dependencies  
- ✅ No installer required for portable builds  
- ✅ Lightweight executable size  
- ✅ Fast startup and low memory usage  
- ✅ Supports common image formats through Windows Imaging Component  
- ✅ Designed for privacy-focused local image viewing  

---


## 📊 Comparison

| Feature | **ImageView** | **Windows Photos** | **IrfanView / XnView** |
|--------|-------------------------|-------------------|------------------------|
| Executable Size | **~1 MB** | ~50 MB+ | ~3–5 MB+ |
| Telemetry / Network | **None** | Yes | Optional |
| Portable | **Yes (.ini)** | No | Partial |
| Deep Zoom | **Yes (GPU streaming)** | Limited | No |
| RAW Preview Optimization | **Yes** | Limited | Plugin-based |
| SVG Support | **Yes (native GPU)** | No | Limited |
| HDR / QOI Support | **Yes** | No | Partial |
| Startup Speed | **Instant** | Slow | Moderate |
| Open Source | **Yes** | No | No |


---

## ✨ Features

### 🖼️ Image Support 

Supports a wide range of formats using WIC + custom decoders:

- **Standard**: JPEG, PNG, BMP, GIF, TIFF, ICO, WebP  
- **Modern**: HEIF, HEIC, AVIF  
- **RAW (Camera)**: CR2, CR3, NEF, DNG, ARW, ORF, RW2 *(via codecs)*  
- **Advanced Formats**:
  - **SVG (Vector rendering, GPU-accelerated)**
  - **HDR (.hdr Radiance with tone mapping from [nothings](https://github.com/nothings/stb))**
  - **QOI ([Quite OK Image](https://github.com/phoboslab/qoi)**
  - **TGA, PSD, PPM, PGM, PBM, PNM**

---

### 🎞️ Animated Images (GIF & Multi-frame)

- Full animated image playback
- Correct frame timing + disposal behavior
- Interactive controls:
  - `Space` → Pause + step frames
  - `Shift + Space` → Resume playback
  - `Shift + ← / →` → Previous / Next frame
  - `Shift + ↑ / ↓` → Jump to first frame

---

### 🔍 Viewing & Navigation

- **Mouse wheel browses images**: scroll up → next image, scroll down → previous image
- Smooth zoom (`Ctrl + Mouse Wheel`, `Ctrl +/-`)
- Cursor-centered zooming
- Click + drag to pan
- Fit to Window (`Ctrl+0` / double-click / middle mouse button)
- Actual Size (`Ctrl+*` / middle mouse button)
- Custom zoom dialog (`Ctrl+Shift+Z`)
- Instant next / previous image navigation
    - Use arrow keys, customizable keys, mouse cursor on sides of screen, mouse buttons, mouse wheel, or right click + scroll 

---

### 🗂️ File Associations & Icons

Each image format gets its own colour-coded file icon in Explorer:

<p align="center">
  <img src="docs/images/filetype-icons.png" alt="ImageView file type icons" width="100%">
</p>

- Register from **Preferences → register file associations**
- ImageView then appears in Windows **Settings → Apps → Default apps** and in **Open with**
- Each format is registered with its own type (`ImageView.JPEG`, `ImageView.PNG`, …), icon and friendly name
- The icons show once ImageView is set as the default app for that type (Windows requires you to pick defaults yourself)

---

### 🚀 Performance (Built for Speed)

- **Asynchronous image loading** → no UI blocking  
- **Directory preloading** → instant browsing  
- **Deep Zoom (GPU-assisted)**:
  - Downscaled preview for huge images
  - Full resolution streamed only when needed
- **RAW preview extraction**:
  - Loads embedded previews (fast)
  - Falls back to full decode only when necessary

---

### 📂 Smart File Handling

- Automatic directory scanning
- Navigate all images in current folder
- Sort by:
  - Name
  - Date Modified
  - File Size
- Ascending / descending sorting

---

### 🎨 Rendering & Visuals

- GPU rendering via **Direct2D + DXGI**
- Smooth scaling (toggle interpolation)
- Optional fade transitions
- Background modes:
  - Grey (default)
  - Black
  - White
  - Checkerboard transparency
- Automatic dark/light title bar

---

### 🛠️ Editing Tools (Non-Destructive)

- Note, OCR and Color Picker were moved to dedicated utilities.
    - Very light OCR tool: [MiniSnip](https://github.com/deminimis/MiniSnip)
    - Extremely light 20 kb colorpicker: [minimal color picker](https://github.com/deminimis/MinimalColorPicker)

- **Crop Tool**
  - `C` → Enable crop
  - Drag selection
  - `Enter` → Apply
  - `Esc` → Cancel

- **Resize Tool**
  - Custom dimensions
  - Aspect ratio lock
  - High-quality scaling (Fant)

- **Transformations**
  - Rotate (90° increments)
  - Flip horizontal
  - EXIF auto-rotation on load

- **Undo System**
  - `Ctrl+Z`
  - Memory-safe multi-step history

---

### 📊 Metadata & OSD

- Built-in EXIF + file metadata parsing
- Toggle OSD (`I`) showing:
  - Format, resolution, DPI
  - File size, attributes
  - Camera data (ISO, aperture, exposure)
  - Author / software

---

### 📁 File Operations

- Open (`Ctrl+O`) or drag & drop
- Save (`Ctrl+S`) with atomic overwrite
- Save As (`Ctrl+Shift+S`)
- Resize + save new file
- Delete (Recycle Bin safe delete)
- Clipboard support:
  - Copy image path
  - Paste images from clipboard
- Open file location instantly

---

### 🔄 Automation

- **Auto-refresh mode**
  - Detects file changes on disk
  - Reloads safely when modified externally

---

### ⚙️ Customization

- Fully customizable keybindings
- Portable `.ini` config
- Preferences include:
  - Always on Top
  - Start Fullscreen
  - Single Instance enforcement
  - Background color
  - Smooth scaling toggle
  - Fade animation toggle
  - OSD toggle
  - Default zoom mode

---

## ⚙️ Technical Highlights

### 🧱 Core Architecture

- **Language**: C++20  
- **Platform**: Native Win32 (no frameworks)  
- **Rendering**:
  - Direct2D (GPU)
  - DirectWrite (text)
  - DXGI swap chain

---

### 🖼️ Image Pipeline (WIC)

- `IWICBitmapDecoder` → load images  
- `IWICFormatConverter` → normalize formats  

**Editing pipeline (non-destructive):**

- Flip/Rotate → `IWICBitmapFlipRotator`  
- Crop → `IWICBitmapClipper`  
- Resize → `IWICBitmapScaler`  
- Convert → `IWICFormatConverter`  

---

### 🎞️ Animation Engine

- Frame-based decoding using WIC metadata
- Custom compositor:
  - Handles disposal modes
  - Maintains frame buffers
- Timer-driven playback system

---

### 🔍 Deep Zoom System

- Large images downscaled (~4K working size)
- High resolution streamed dynamically using:
  - `ID2D1ImageSource`
- Prevents VRAM spikes and improves responsiveness

---

### 🧵 Multithreading

- Background threads for:
  - Image decoding
  - Directory scanning
  - Preloading images
- UI thread synchronized via `WM_APP` messages

---

### 🧠 Smart Loading

- Full file read (avoids file locks)
- RAW/TIFF preview extraction
- Native codec downscaling when possible
- CPU fallback scaler when needed

---

### 📦 Extended Format Support

- **SVG**
  - Rendered via `DrawSvgDocument` (GPU)

- **HDR**
  - Decoded via `stb_image`
  - Tone-mapped to display space

- **QOI**
  - Decoded via embedded `qoi.h`

---

### 💾 Portable Configuration

- Settings stored in `MIV-settings.ini` next to the executable (falls back to `%LOCALAPPDATA%\deminimis\ImageView` when that folder is read-only)
- Settings never go in the registry; the registry is only written if you choose to register file associations
- Fully portable between systems

---

### 🔒 Safety & Reliability

- Atomic saves (temp file replacement)
- Recycle Bin deletion (recoverable)
- Memory-limited undo stack
- Large image safeguards


---

## 🔨 Building

- Open `ImageView.sln` in Visual Studio (Desktop development with C++) and build **Release | x64**
- Icons are generated by scripts (Python + Pillow); rerun after changing their design:
  - `python tools/make_app_icon.py` → `src/app.ico`
  - `python tools/make_filetype_icons.py` → `src/icons/*.ico`

---

## 🎯 Philosophy

> **Do one thing extremely well.**

ImageView is built to be:

- ⚡ Fast  
- 🧠 Smart  
- 🔒 Private  
- 📦 Tiny  
- 🧩 Complete  

No telemetry. No dependencies. No bloat.

Just a **powerful, minimal image viewer for Windows**.

Disclaimer: This readme was redone by CoPilot to add flashy icons and dumb advertisement/SEO language. 


