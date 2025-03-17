# Libraries and Tools Documentation

This document outlines all the libraries and tools used in the Angiogram Analysis System project.

## Core Libraries

### 1. Flask
- **Version**: 3.1.0+
- **Purpose**: Web framework to create the application backend
- **Functionality**: 
  - Handles HTTP requests and responses
  - Routes incoming traffic to appropriate handler functions
  - Manages application configuration and environments
  - Serves static files and renders templates
- **Usage in project**: Creates the web application interface and API endpoints for angiogram analysis

### 2. Gunicorn
- **Version**: 23.0.0+
- **Purpose**: Production-grade WSGI HTTP server
- **Functionality**: 
  - Manages multiple worker processes
  - Handles request concurrency
  - Provides performance optimization for production environments
- **Usage in project**: Serves the Flask application in a production environment

### 3. Flask-SQLAlchemy
- **Version**: 3.1.1+
- **Purpose**: SQL toolkit and Object-Relational Mapping (ORM) for Flask
- **Functionality**: 
  - Simplifies database operations
  - Provides model definitions
  - Handles database migrations
- **Usage in project**: Manages data persistence and database operations

## Image Processing Libraries

### 4. NumPy
- **Version**: 2.2.3+
- **Purpose**: Fundamental package for scientific computing
- **Functionality**: 
  - Provides multi-dimensional array objects
  - Mathematical functions for operating on arrays
  - Tools for analyzing and manipulating numerical data
- **Usage in project**: Used for image analysis, numerical computations on image data, and feature extraction

### 5. Pillow (PIL Fork)
- **Version**: 11.1.0+
- **Purpose**: Python Imaging Library 
- **Functionality**: 
  - Image opening, manipulation, and saving
  - Format conversion
  - Image filtering and enhancement
- **Usage in project**: Handles all image processing tasks, including loading angiogram images, converting formats, and preparing images for analysis

## Machine Learning / Deep Learning (Optional)

### 6. PyTorch
- **Version**: 2.6.0+
- **Purpose**: Deep learning framework
- **Functionality**: 
  - Neural network construction and training
  - Model deployment
  - GPU acceleration
- **Usage in project**: Loads and runs the pre-trained blockage detection model for enhanced analysis

### 7. TorchVision
- **Version**: 0.21.0+
- **Purpose**: Computer vision package for PyTorch
- **Functionality**: 
  - Provides datasets, model architectures, and image transformations
  - Includes pre-trained models
- **Usage in project**: Supports the PyTorch model with specific vision-related transformations and utilities

## Database Connectivity

### 8. psycopg2-binary
- **Version**: 2.9.10+
- **Purpose**: PostgreSQL adapter for Python
- **Functionality**: 
  - Connects Python applications to PostgreSQL databases
  - Provides efficient and secure database operations
- **Usage in project**: Enables the application to connect to and interact with the PostgreSQL database

## Additional Libraries

### 9. email-validator
- **Version**: 2.2.0+
- **Purpose**: Email validation library
- **Functionality**: 
  - Validates email address syntax
  - Checks domain validity
- **Usage in project**: Used in form validation for user registration or contact forms

### 10. trafilatura
- **Version**: 2.0.0+
- **Purpose**: Web scraping library
- **Functionality**: 
  - Extracts text content from web pages
  - Cleans and normalizes extracted content
- **Usage in project**: Optional utility for gathering or processing external textual content

## Frontend Technologies

### 11. Bootstrap
- **Version**: 5.3+
- **Purpose**: CSS framework for responsive web design
- **Functionality**: 
  - Provides pre-designed UI components
  - Responsive grid system
  - Styling utilities
- **Usage in project**: Creates a modern, responsive user interface for the angiogram analysis system

### 12. JavaScript (Vanilla JS)
- **Purpose**: Client-side scripting language
- **Functionality**: 
  - Handles user interactions
  - Manages DOM manipulations
  - Implements AJAX calls to backend APIs
- **Usage in project**: Provides interactive features, like drag-and-drop file uploads and dynamic result displays

## Development Tools

### 13. Git
- **Purpose**: Version control system
- **Functionality**: 
  - Tracks changes to code
  - Facilitates collaboration
  - Manages code history
- **Usage in project**: Manages source code versions and facilitates development collaboration

### 14. Replit
- **Purpose**: Cloud-based development environment
- **Functionality**: 
  - Code editing
  - Project hosting
  - Collaboration features
- **Usage in project**: Provides the development and hosting platform for the application

## Deployment Tools

### 15. Gunicorn Workflow
- **Purpose**: Application server configuration
- **Functionality**: 
  - Manages application startup
  - Handles process lifecycle
  - Configures server parameters
- **Usage in project**: Ensures the application runs reliably in production environments