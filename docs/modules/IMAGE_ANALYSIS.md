# Medical Image Analysis Module Documentation

## Overview

The Image Analysis module is the core component of CardioVision.AI that processes MRI images to detect angiogram blockages. It uses advanced image processing techniques and deep learning models to perform medical analysis and generate diagnostic results.

## File Structure

- **`model.py`**: Contains the `AngiogramAnalyzer` class with analysis logic
- **`model_utils.py`**: Helper functions for image analysis and model integration

## Dependencies

- **PyTorch**: Deep learning framework for model inference
- **TorchVision**: Computer vision utilities for PyTorch
- **NumPy**: For numerical operations on image data
- **Pillow (PIL)**: For basic image processing tasks

## Core Components

### `AngiogramAnalyzer` Class

The central class for medical image analysis with the following key methods:

#### `__init__(self)`

```python
def __init__(self):
```

- **Purpose**: Initializes the analyzer with model paths and configuration
- **Implementation**: Sets up model paths, confidence thresholds, and analysis parameters

#### `is_valid_medical_image(self, image)`

```python
def is_valid_medical_image(self, image):
    """Validate that the image is a black and white medical scan."""
```

- **Purpose**: Verifies that the uploaded image is a valid medical scan
- **Parameters**: `image` - PIL Image object
- **Returns**: Boolean indicating if the image is valid
- **Validation Checks**:
  - Image is grayscale or can be converted to grayscale
  - Image has appropriate dimensions
  - Image has suitable contrast for medical analysis

#### `analyze_image(self, image_data)`

```python
def analyze_image(self, image_data):
    """Analyze angiogram image using either ML model or heuristic analysis."""
```

- **Purpose**: Main entry point for image analysis
- **Parameters**: `image_data` - Path to the image or image data
- **Returns**: Dictionary containing analysis results with:
  - Blockage detection information
  - Confidence scores
  - Location information
  - Severity classification
  - Treatment recommendations
- **Process**:
  1. Validates the image
  2. Attempts model-based analysis using PyTorch
  3. Falls back to heuristic analysis if model fails
  4. Formats and returns the results

#### `perform_model_analysis(self, image)`

```python
def perform_model_analysis(self, image):
    """Analyze image using the pre-trained model for enhanced accuracy."""
```

- **Purpose**: Uses the pre-trained deep learning model for analysis
- **Parameters**: `image` - Preprocessed image data
- **Returns**: Detection results with confidence scores
- **Implementation**:
  - Loads the PyTorch model (`best.pt`)
  - Preprocesses the image for model input
  - Runs inference
  - Processes model output to extract blockage information

#### `perform_heuristic_analysis(self, image)`

```python
def perform_heuristic_analysis(self, image):
    """Perform advanced heuristic analysis without relying on ML models."""
```

- **Purpose**: Backup analysis method when model-based analysis is unavailable
- **Parameters**: `image` - Preprocessed image data
- **Returns**: Detection results based on image processing
- **Implementation**:
  - Uses image processing techniques (edge detection, thresholding)
  - Analyzes image intensity and patterns
  - Identifies potential blockage regions
  - Calculates confidence based on image properties

#### Severity Classification Methods

```python
def get_severity_classification(self, confidence):
    """Classify blockage severity based on confidence score."""
```

- **Purpose**: Translates numerical detection confidence to medical severity
- **Parameters**: `confidence` - Detection confidence score (0-1)
- **Returns**: Severity category (None, Mild, Moderate, Severe, Complete)
- **Thresholds**:
  - No blockage: < 0.2
  - Mild: 0.2 - 0.4
  - Moderate: 0.4 - 0.6
  - Severe: 0.6 - 0.8
  - Complete: > 0.8

#### Recommendation Generation

```python
def generate_recommendations(self, severity):
    """Generate recommendations based on blockage severity."""
```

- **Purpose**: Provides medical recommendations based on analysis
- **Parameters**: `severity` - The blockage severity category
- **Returns**: Structured recommendations for treatment
- **Categories**:
  - Medical follow-up needs
  - Medication recommendations
  - Lifestyle changes
  - Potential procedures to consider
  - Monitoring requirements

## Helper Utility Methods

The class contains multiple helper methods for detailed analysis:

- `_detect_location_from_bbox`: Determines vessel location from bounding box
- `_calculate_vessel_health_score`: Estimates vessel health
- `_determine_vessel_status`: Classifies vessel condition
- `_generate_vessel_details`: Creates detailed vessel description
- `_calculate_blood_flow_score`: Estimates blood flow impact
- `_calculate_stenosis_percentage`: Estimates stenosis percentage
- `_calculate_calcification_score`: Estimates calcification level
- `_calculate_vessel_diameter`: Estimates vessel diameter reduction

## External Model Integration

The `model_utils.py` file contains the `analyze_mri_image` function that serves as an integration point:

```python
def analyze_mri_image(image_path):
    """
    Analyze an MRI image for angiogram blockage detection
    
    Args:
        image_path (str): Path to the MRI image file
        
    Returns:
        dict: Analysis results including blockage level and confidence
    """
```

- **Purpose**: Interface between the web application and the analysis module
- **Parameters**: `image_path` - Path to the uploaded image
- **Returns**: Analysis results in a format ready for the web application
- **Implementation**: Creates an AngiogramAnalyzer instance and calls its methods

## Analysis Result Structure

The analysis results are returned in a structured format:

```json
{
  "blockage_detected": true/false,
  "confidence": 0.75,
  "location": "Left Coronary Artery",
  "severity": "Severe",
  "stenosis_percentage": "75%",
  "vessel_health": {
    "score": 3.2,
    "status": "Compromised",
    "details": "..."
  },
  "blood_flow": {
    "score": 2.8,
    "status": "Reduced",
    "details": "..."
  },
  "recommendations": {
    "follow_up": "Immediate cardiologist consultation",
    "medications": "Consider antiplatelet therapy",
    "lifestyle": "Reduce sodium intake, increase physical activity",
    "procedures": "Angioplasty may be necessary",
    "monitoring": "Weekly blood pressure monitoring"
  }
}
```

## Error Handling

The module includes robust error handling:

1. **Image Validation**: Checks for valid medical images before processing
2. **Model Fallback**: Uses heuristic analysis if model-based analysis fails
3. **Graceful Degradation**: Returns partial analysis if complete analysis is not possible
4. **Formatted Error Results**: Provides structured error information when analysis fails completely

## Future Enhancements

Potential improvements for the image analysis module:

1. **Multiple Model Support**: Integrate with additional pre-trained models
2. **Enhanced Vessel Recognition**: Improve identification of specific vessel segments
3. **Temporal Analysis**: Support for comparing images over time
4. **Integrated AI Explainability**: Visual explanations of AI detection results
5. **3D Image Support**: Add capability for processing 3D imaging data