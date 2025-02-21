# CardioVision AI: Angiogram Analysis System

## 🔬 System Overview
CardioVision AI is an advanced medical imaging system that uses Vision Transformers (ViT) to analyze angiogram images for detecting arterial blockages and providing medical recommendations.

### 🏗️ Architecture Components

1. **Frontend Layer**
   - Built with Bootstrap and vanilla JavaScript
   - Interactive UI with drag-and-drop image upload
   - Real-time analysis feedback
   - Animated loading states and transitions
   - Location-based hospital recommendations

2. **Backend Layer (Flask)**
   - RESTful API endpoints for image processing
   - Secure file handling and validation
   - Error handling and logging
   - Hospital recommendation system

3. **AI Model Layer**
   - Vision Transformer (ViT) architecture
   - Optimized for angiogram analysis
   - Confidence scoring system
   - Blockage detection and severity classification

## 🚀 Local Installation Guide

### Prerequisites
- Python 3.11+
- Git
- Web browser with JavaScript enabled
- Internet connection (for initial setup)

### Step-by-Step Installation

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd cardio-vision-ai
   ```

2. **Setup Python Environment**
   ```bash
   # Create and activate virtual environment
   python -m venv venv

   # On Windows
   .\venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   # Install required packages
   pip install torch torchvision transformers flask pillow numpy flask-sqlalchemy email-validator gunicorn psycopg2-binary
   ```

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