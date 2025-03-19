# CardioVision.AI - Project Manual

## Introduction

CardioVision.AI is a medical web application designed for angiogram blockage detection using MRI imaging. This comprehensive system provides healthcare professionals with tools for patient management, medical image analysis, hospital mapping, and report generation.

## System Architecture

The application follows a modular architecture with the following components:

1. **Web Application Layer**: Built with Flask, handles HTTP requests, user sessions, and template rendering
2. **Authentication System**: Manages user registration, login/logout, and session security
3. **Data Storage Layer**: Uses Excel files and JSON for storing patient records and user data
4. **Medical Image Analysis**: Processes MRI images to detect angiogram blockages
5. **Geolocation Services**: Provides hospital mapping and proximity search
6. **Reporting System**: Generates PDF medical reports based on analysis results

## Installation

1. Clone the repository
2. Install dependencies:
   ```
   pip install -r dependencies.txt
   ```
3. Run the application:
   ```
   python main.py
   ```
   Or with Gunicorn:
   ```
   gunicorn --bind 0.0.0.0:5000 --reuse-port --reload main:app
   ```

## Project Structure

- `/app.py`: Main application file with routes and core functionality
- `/auth.py`: Authentication related functions
- `/main.py`: Application entry point
- `/model.py`: AngiogramAnalyzer class and related functionalities
- `/model_utils.py`: Utilities for medical image analysis
- `/map_utils.py`: Geolocation and hospital mapping functions
- `/excel_utils.py`: Patient data management with Excel
- `/pdf_generator.py`: PDF report generation
- `/static/`: Static files (CSS, JavaScript, images)
- `/templates/`: HTML templates
- `/uploads/`: Directory for uploaded MRI images
- `/reports/`: Generated PDF reports
- `/data/`: Application data including user records
- `/docs/`: Documentation files

## Features

### 1. User Authentication
- User registration with email and password
- Secure login/logout functionality
- Session management

### 2. Patient Management
- Add new patients with personal and medical details
- Upload MRI images for analysis
- View and manage patient records

### 3. Medical Image Analysis
- Analyze MRI images for angiogram blockage
- Detect blockage levels and locations
- Generate treatment recommendations based on analysis

### 4. Hospital Mapping
- Locate nearby hospitals based on user location
- Display hospital details (name, address, contact information)
- Calculate distances to nearby medical facilities

### 5. Reporting
- Generate comprehensive PDF medical reports
- Include patient details, analysis results, and recommendations
- Download and share reports with patients or other medical professionals

## User Guide

### Registration and Login
1. Navigate to the login page
2. Click "Register" to create a new account
3. Enter email and password
4. Return to login page and enter credentials

### Adding a New Patient
1. Navigate to "New Analysis" 
2. Fill out patient information form
3. Upload MRI image
4. Submit for analysis

### Viewing Analysis Results
1. After submission, the analysis result will be displayed
2. View blockage level, location, and recommendations
3. Download PDF report if needed

### Using Hospital Map
1. Navigate to "Hospital Locator"
2. Allow location access if prompted
3. View nearby hospitals on map
4. Check hospital details in the list below

### Managing Patient Records
1. Navigate to "Patient Records"
2. View list of all patients
3. Use search and filter options to find specific records
4. Click "View" to see detailed patient information and analysis

## Maintenance

### Data Backup
- Excel files in the `/data/` directory should be backed up regularly
- Patient MRI images in `/uploads/` should be included in backups

### Server Requirements
- Minimum 2GB RAM, 1GB disk space
- Python 3.8 or newer
- Network access for geolocation services

## Troubleshooting

### Common Issues
1. **Login Issues**: Check user credentials in data/users.json
2. **Image Upload Failures**: Verify uploads directory permissions
3. **Hospital Map Not Loading**: Check internet connection for map services
4. **PDF Generation Errors**: Ensure FPDF library is properly installed

### Error Logging
- Application logs are available in the console output
- Enable detailed logging by checking debug settings in app.py

## Support and Contact

For technical support or feature requests, please contact the development team at support@cardiovision.ai.