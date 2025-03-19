# PDF Reporting Module Documentation

## Overview

The Reporting module generates comprehensive medical reports in PDF format based on patient information and analysis results. It creates professional, printable documents suitable for medical record-keeping and patient information.

## File Structure

- **`pdf_generator.py`**: Contains the `MedicalReportPDF` class and report generation functions

## Dependencies

- **FPDF**: PDF generation library for Python
- **OS**: For file path operations
- **UUID**: For generating unique filenames
- **Datetime**: For report timestamps

## Core Components

### `MedicalReportPDF` Class

A custom class extending FPDF with specialized methods for medical report generation:

#### `__init__(self)`

```python
def __init__(self):
```

- **Purpose**: Initializes the PDF object with appropriate settings
- **Implementation**: Sets up page size, margins, auto page break, and fonts

#### `header(self)`

```python
def header(self):
```

- **Purpose**: Defines the header that appears on every page
- **Implementation**: 
  - Adds CardioVision.AI logo
  - Adds report title
  - Adds separator line
  - Sets appropriate text color and font

#### `footer(self)`

```python
def footer(self):
```

- **Purpose**: Defines the footer that appears on every page
- **Implementation**: 
  - Shows page numbers
  - Adds disclaimer text
  - Sets appropriate text color and font

#### `chapter_title(self, title)`

```python
def chapter_title(self, title):
    """Add a chapter title"""
```

- **Purpose**: Adds a formatted section title to the report
- **Parameters**: `title` - The title text
- **Implementation**: 
  - Formats with appropriate font, size, and style
  - Adds spacing before and after the title

#### `chapter_body(self, content)`

```python
def chapter_body(self, content):
    """Add chapter content"""
```

- **Purpose**: Adds formatted content text to the report
- **Parameters**: `content` - The content text
- **Implementation**: 
  - Sets appropriate font and size
  - Handles text wrapping and formatting

#### `add_patient_info(self, patient_data)`

```python
def add_patient_info(self, patient_data):
    """Add patient information section"""
```

- **Purpose**: Adds the patient details section to the report
- **Parameters**: `patient_data` - Dictionary of patient information
- **Implementation**: 
  - Creates a table with patient details
  - Includes demographic and contact information
  - Formats data in a readable layout

#### `add_analysis_result(self, analysis_result)`

```python
def add_analysis_result(self, analysis_result):
    """Add analysis result section"""
```

- **Purpose**: Adds the MRI analysis results to the report
- **Parameters**: `analysis_result` - Dictionary of analysis information
- **Implementation**: 
  - Shows blockage detection results
  - Includes severity and location information
  - Displays confidence scores and measurements
  - Includes vessel health and blood flow details

#### `add_doctor_recommendation(self)`

```python
def add_doctor_recommendation(self):
    """Add doctor's recommendation section"""
```

- **Purpose**: Adds a section for doctor recommendations
- **Implementation**: 
  - Creates a formatted section with blank lines for handwritten notes
  - Includes signature space
  - Adds date field

#### `add_disclaimer(self)`

```python
def add_disclaimer(self):
    """Add legal disclaimer"""
```

- **Purpose**: Adds legal and medical disclaimers to the report
- **Implementation**: 
  - Adds formatted disclaimer text
  - Uses small font size and different styling

### `generate_report` Function

The main function that creates a complete medical report:

```python
def generate_report(patient_data):
    """
    Generate a PDF medical report based on patient data and analysis results
    
    Args:
        patient_data (dict): Patient information and analysis results
        
    Returns:
        str: Path to the generated PDF file
    """
```

- **Purpose**: Orchestrates the creation of a complete PDF report
- **Parameters**: `patient_data` - Dictionary containing all patient and analysis data
- **Returns**: File path to the generated PDF
- **Process**:
  1. Creates a unique filename for the report
  2. Initializes a new MedicalReportPDF instance
  3. Adds the title page
  4. Adds patient information section
  5. Adds analysis results section
  6. Adds doctor recommendation section
  7. Adds disclaimer
  8. Saves the PDF to the reports directory
  9. Returns the file path for downstream use

## PDF Report Structure

The generated PDF follows this structure:

1. **Title Page**:
   - CardioVision.AI header and logo
   - Report title and date
   - Document type identification

2. **Patient Information**:
   - Name, age, gender
   - Contact details
   - Address information
   - Referring doctor (if available)

3. **Analysis Results**:
   - Blockage detection status
   - Severity classification
   - Location information
   - Confidence scores and measurements
   - Vessel health assessment
   - Blood flow evaluation
   - Visual representations of findings

4. **Recommendations**:
   - Treatment suggestions based on severity
   - Follow-up recommendations
   - Medication considerations
   - Lifestyle adjustments
   - Monitoring requirements

5. **Doctor's Notes**:
   - Space for additional handwritten notes
   - Signature area
   - Date field

6. **Disclaimer**:
   - Legal disclaimer about automated analysis
   - Recommendation for professional medical consultation
   - Data privacy statement

## File Storage

Generated reports are saved in the `/reports/` directory with unique filenames:

- Filename format: `report_{patient_id}_{timestamp}.pdf`
- Each report is associated with a specific patient record
- File paths are stored in the patient record for future reference

## Usage Example

```python
# Generate a report for a patient
patient_data = {
    'name': 'John Smith',
    'age': 65,
    'gender': 'Male',
    'address': '123 Main St, Anytown',
    'mobile': '555-123-4567',
    'email': 'john@example.com',
    'doctor': 'Dr. Jane Williams',
    'notes': 'Patient has history of hypertension',
    'analysis_result': {
        'blockage_detected': True,
        'confidence': 0.75,
        'location': 'Left Coronary Artery',
        'severity': 'Severe',
        'recommendations': {...}
    }
}

# Generate the PDF report
report_path = generate_report(patient_data)

# The report_path can be used to serve the file for download
```

## Future Enhancements

Potential improvements for the reporting module:

1. **Interactive PDFs**: Create PDFs with interactive elements
2. **Multiple Report Templates**: Support different report layouts for different purposes
3. **Digital Signatures**: Add capability for digital signatures
4. **Image Embedding**: Include annotated MRI images in the report
5. **Multi-language Support**: Generate reports in different languages
6. **Comparison Reports**: Show comparison between multiple analyses over time