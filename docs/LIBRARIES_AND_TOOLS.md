# Python Libraries and Tools Used in CardioVision.AI

This document provides a detailed overview of all the Python libraries and tools used in the CardioVision.AI project, explaining their specific purposes and functionalities.

## Web Framework

### Flask
- **Version**: 3.1.0+
- **Purpose**: Main web framework for building the application
- **Usage in Project**: 
  - Routing and URL handling
  - Template rendering with Jinja2
  - Session management
  - Form processing
  - File uploads
  - Static file serving

### Werkzeug
- **Version**: 3.0.1+
- **Purpose**: WSGI utility library used by Flask
- **Usage in Project**:
  - Secure filename handling
  - Password hashing and security
  - HTTP utilities
  - Debugging tools

### Gunicorn
- **Version**: 23.0.0+
- **Purpose**: WSGI HTTP Server for production deployment
- **Usage in Project**:
  - Serving the Flask application
  - Managing worker processes
  - Handling HTTP requests

## Data Management

### Pandas
- **Version**: 2.1.1+
- **Purpose**: Data manipulation and analysis
- **Usage in Project**:
  - Patient record management
  - Data structures for analysis results
  - Statistical operations

### OpenPyXL
- **Version**: 3.1.2+
- **Purpose**: Excel file reading and writing
- **Usage in Project**:
  - Storing patient records in Excel format
  - Reading and updating patient data
  - Managing admin tracking records

### SQLAlchemy (via Flask-SQLAlchemy)
- **Version**: 3.1.1+
- **Purpose**: SQL toolkit and Object-Relational Mapping (ORM)
- **Usage in Project**:
  - Database integration (if needed in future)
  - ORM capabilities for structured data access

## Image Processing

### Pillow (PIL Fork)
- **Version**: 11.1.0+
- **Purpose**: Python Imaging Library
- **Usage in Project**:
  - MRI image processing
  - Image manipulation and analysis
  - Image validation

### NumPy
- **Version**: 2.2.3+
- **Purpose**: Numerical computations and array operations
- **Usage in Project**:
  - Image data manipulation
  - Mathematical operations for image analysis
  - Array handling for analysis results

## Deep Learning

### PyTorch
- **Version**: 2.6.0+
- **Purpose**: Deep learning framework
- **Usage in Project**:
  - Loading and using the pre-trained angiogram analysis model
  - Running neural network inference
  - Image tensor operations

### TorchVision
- **Version**: 0.21.0+
- **Purpose**: Computer vision tools and dataset utilities for PyTorch
- **Usage in Project**:
  - Image transformations
  - Pre-trained model utilization
  - Vision-related utilities

## Document Generation

### FPDF
- **Version**: 1.7.2+
- **Purpose**: PDF document generation
- **Usage in Project**:
  - Creating medical reports
  - Formatting patient and analysis data
  - Including images in reports

## Web Services and API Integration

### Requests
- **Version**: 2.31.0+
- **Purpose**: HTTP library for API calls
- **Usage in Project**:
  - Fetching hospital data from external APIs
  - Geocoding services
  - External service integration

### Trafilatura
- **Version**: 2.0.0+
- **Purpose**: Web scraping and text extraction
- **Usage in Project**:
  - Hospital data retrieval
  - Structured data extraction from web sources

## Validation and Security

### Email-Validator
- **Version**: 2.2.0+
- **Purpose**: Email validation
- **Usage in Project**:
  - Validating user email addresses
  - Form input validation

## Utility Libraries

### UUID
- **Purpose**: Generating unique identifiers
- **Usage in Project**:
  - Creating unique filenames for uploads
  - Patient record IDs
  - Report tracking

### JSON
- **Purpose**: JSON data processing
- **Usage in Project**:
  - User data storage
  - Configuration files
  - Data serialization/deserialization

### OS and OS.Path
- **Purpose**: Operating system interface
- **Usage in Project**:
  - File path operations
  - Directory management
  - Environment variable access

### Logging
- **Purpose**: Application logging
- **Usage in Project**:
  - Error logging
  - Application event tracking
  - Debugging information