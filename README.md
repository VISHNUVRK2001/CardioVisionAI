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

### 🔄 Data Flow

1. **Image Upload**
   - User uploads angiogram image
   - Frontend validates format and size
   - Image sent to Flask backend

2. **Processing**
   - Backend preprocesses image for ViT model
   - Model analyzes and detects blockages
   - Confidence scores calculated
   - Results formatted with recommendations

3. **Results Display**
   - Analysis results shown with confidence levels
   - Severity classification displayed
   - Medical recommendations provided
   - Nearby hospitals suggested based on location

## 🚀 Installation Guide

### Prerequisites
- Python 3.11+
- Node.js 18+ (for development)
- GPU recommended but not required

### Setup Steps

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd cardio-vision-ai
   ```

2. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Variables**
   Create a `.env` file with:
   ```
   FLASK_APP=app.py
   FLASK_ENV=development
   SESSION_SECRET=your-secret-key
   ```

4. **Running the Application**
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

3. **Result Generation**
   - Location identification
   - Severity assessment
   - Medical recommendations
   - Hospital suggestions based on geolocation

### Frontend Components

1. **User Interface**
   - Responsive Bootstrap layout
   - Dark theme optimization
   - Interactive elements
   - Smooth animations

2. **JavaScript Features**
   - Drag-and-drop upload
   - Real-time preview
   - Progress indicators
   - Dynamic content loading
   - Geolocation integration

### Backend API Endpoints

1. **POST /predict**
   - Accepts angiogram images
   - Returns analysis results
   - Includes confidence scores
   - Provides recommendations

2. **GET /health**
   - System health check
   - API status monitoring

## 📊 Performance Metrics

- Image processing time: ≤2s (GPU), ≤5s (CPU)
- Confidence threshold: ≥90%
- Supported image formats: JPG, PNG
- Max image size: 10MB

## 🔐 Security Features

- Secure file validation
- Input sanitization
- Error handling
- Session management
- Rate limiting

## 📱 Future Enhancements

- Multiple model support
- Enhanced visualization
- Advanced medical recommendations
- Real-time analysis
- Mobile app integration
