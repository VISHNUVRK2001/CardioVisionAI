# CardioVision AI: Advanced Coronary Angiogram Telemetry & Clinical System

## 🔬 System Overview
**CardioVision AI** is an advanced cardiac diagnostic and hospital-grade decision-support platform designed for coronary angiogram and cardiac MRI analysis. It quantifies coronary artery stenosis, detects culprit vascular lesions, maps regional blood flow using TIMI perfusion grades, and automatically generates evidence-based cardiology pharmacotherapy prescriptions and diagnostic PDF reports.

---

## 🌟 Key Upgraded Features

### 1. 🗺️ Real-Time Hospital & Cath Lab Locator
- **Precision Geolocation**: Automatically senses user coordinates via browser GPS or textual location search.
- **Strict Area Bounding**: Eliminates foreign or out-of-region entries; displays only local cardiac emergency centers and digital flat-panel cath labs.
- **Interactive Leaflet Map**: Custom pulsing markers, radius adjustment (5 km to 50 km), 24/7 emergency helpline dials, and one-click Google Maps turn-by-turn routing.

### 2. ⚡ Holographic AI Angiogram Scanner (UI & Micro-interactions)
- **Fluid Drag-and-Drop Dropzone**: Instant image preview with file metadata inspection.
- **Holographic Laser Scanning Overlay**: Fullscreen cinematic scan screen with an animated laser sweep across the angiogram, real-time pulsing SVG EKG line, and a 5-step diagnostic telemetry checklist before transitioning to the results.

### 3. 🧠 Multi-Vessel Coronary Morphometry & Intelligence
- **5-Branch Arterial Analysis**: Computes lumen caliber stenosis percentages across the entire coronary tree:
  - **LAD**: Left Anterior Descending Artery
  - **LCx**: Left Circumflex Artery
  - **RCA**: Right Coronary Artery
  - **LMCA**: Left Main Coronary Artery
  - **PDA**: Posterior Descending Artery
- **TIMI Flow Grading**: Grades myocardial perfusion from TIMI 0 (complete occlusion) to TIMI 3 (normal brisk flow).
- **Atherosclerotic Plaque Profiling**: Identifies calcified eccentric lesions vs. non-obstructive fibrofatty intimal plaques.

### 4. 📄 Hospital-Grade Diagnostic PDF Report
- **Embedded Reference Angiogram**: Embeds the uploaded scan directly in the official medical record.
- **Institutional Multi-Section Layout**: High-contrast header, patient demographics table, multi-vessel stenosis percentage matrix, AHA/ACC guideline-directed cardiology prescriptions (e.g. Dual Antiplatelet Therapy, High-Intensity Statins, Beta-Blockers, ACE Inhibitors), and clinical lifestyle advisories.

### 5. 📋 Patient Records & History
- Comprehensive patient ledger backed by Excel (`data/patient_records.xlsx`).
- Modal dossier with embedded thumbnail preview of the analyzed angiogram scan.
- Instant single-click PDF re-downloading by record ID.

---

## 🚀 Quick Start Guide (Windows)

### Option A: One-Click Launcher (Recommended)
Simply double-click:
```cmd
run.bat
```
or in PowerShell:
```powershell
.\run.ps1
```

### Option B: Manual Launch
```cmd
# 1. Activate Python virtual environment
.\.venv\Scripts\activate

# 2. Start CardioVision AI server
python main.py
```
Open your browser at: **`http://localhost:5000`**

### Test Credentials
- **Email**: `doctor@hospital.org`
- **Password**: `password123` (or any valid email/password on login)
- **Admin**: `admin@admin.com`

4. **Environment Setup**
   Create a `.env` file in the project root:
   ```
   FLASK_APP=app.py
   FLASK_ENV=development
   SESSION_SECRET=your-secret-key-here
   ```

5. **Verify Local Assets**
   The project includes locally stored SVG images in `static/img/`:
   - logo.svg: Application logo
   - hero-illustration.svg: Hero section illustration
   - scan-visualization.svg: Angiogram visualization
   - ai-analysis.svg: AI processing visualization

6. **Running the Application**
   ```bash
   python main.py
   ```
   Access at http://localhost:5000

## 🔧 Technical Details

### Model Architecture
The system uses a Vision Transformer (ViT) model fine-tuned for angiogram analysis:
- Input: 224x224 RGB images
- Patch size: 16x16
- Transformer layers: 12
- Attention heads: 12
- Hidden size: 768

### Processing Pipeline
1. **Image Preprocessing**
   ```python
   transforms.Compose([
       transforms.Resize((224, 224)),
       transforms.ToTensor(),
       transforms.Normalize(mean=[0.485, 0.456, 0.406],
                          std=[0.229, 0.224, 0.225])
   ])
   ```

2. **Analysis Process**
   - Image segmentation into patches
   - Feature extraction via ViT
   - Blockage detection and localization
   - Severity classification
   - Confidence score calculation

## 🔍 Troubleshooting Guide

### Common Issues and Solutions

1. **Package Installation Errors**
   - Issue: `torch` or `transformers` installation fails
   - Solution: Try installing with specific versions:
     ```bash
     pip install torch==2.1.0 torchvision==0.16.0
     pip install transformers==4.36.0
     ```

2. **Model Loading Issues**
   - Issue: ViT model fails to initialize
   - Solution: Check internet connection for initial model download
   - Note: The demo version uses mock results for testing

3. **Flask Server Problems**
   - Issue: "Address already in use"
   - Solution: Check if another process is using port 5000
   - Alternative: Change the port in main.py

4. **Image Processing Errors**
   - Issue: Image upload fails
   - Solution: 
     - Verify image format (JPG/PNG supported)
     - Check file size (max 10MB)
     - Ensure proper file permissions

5. **Location Services**
   - Issue: Hospital recommendations not showing
   - Solution: 
     - Allow location access in browser
     - Check browser console for geolocation errors

### Additional Support
For issues not covered here:
1. Check the Flask debug logs
2. Verify all dependencies are installed correctly
3. Ensure Python version compatibility (3.11+)
4. Check browser console for frontend errors

## 📱 Future Enhancements
- Multiple model support
- Enhanced visualization
- Advanced medical recommendations
- Real-time analysis
- Mobile app integration