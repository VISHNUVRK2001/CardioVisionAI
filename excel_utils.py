import os
import pandas as pd
import uuid
from datetime import datetime
import logging

# Configure logging
logger = logging.getLogger(__name__)

# Path to the patient records Excel file
PATIENT_RECORDS_FILE = 'data/patient_records.xlsx'

def initialize_excel_file():
    """Initialize the Excel file if it doesn't exist"""
    if not os.path.exists(PATIENT_RECORDS_FILE):
        columns = [
            'id', 'name', 'age', 'gender', 'address', 'mobile', 'email',
            'doctor', 'notes', 'mri_image_path', 'analysis_result',
            'report_path', 'date_created'
        ]
        
        df = pd.DataFrame(columns=columns)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(PATIENT_RECORDS_FILE), exist_ok=True)
        
        # Save the empty DataFrame to Excel
        with pd.ExcelWriter(PATIENT_RECORDS_FILE, engine='openpyxl') as writer:
            df.to_excel(writer, index=False)
            
        logger.info(f"Initialized Excel file: {PATIENT_RECORDS_FILE}")

def save_patient_data(patient_data):
    """
    Save patient data to the Excel file
    
    Args:
        patient_data (dict): Patient information to save
        
    Returns:
        str: The ID of the saved patient record
    """
    try:
        # Initialize Excel file if it doesn't exist
        initialize_excel_file()
        
        # Try to read existing data
        try:
            df = pd.read_excel(PATIENT_RECORDS_FILE)
        except Exception as e:
            logger.error(f"Error reading Excel file: {e}")
            # If there's an error reading, create a new DataFrame
            columns = [
                'id', 'name', 'age', 'gender', 'address', 'mobile', 'email',
                'doctor', 'notes', 'mri_image_path', 'analysis_result',
                'report_path', 'date_created'
            ]
            df = pd.DataFrame(columns=columns)
        
        # Generate a unique ID for the patient
        patient_id = str(uuid.uuid4())
        
        # Prepare data for insertion
        new_record = {
            'id': patient_id,
            'name': patient_data.get('name', ''),
            'age': patient_data.get('age', ''),
            'gender': patient_data.get('gender', ''),
            'address': patient_data.get('address', ''),
            'mobile': patient_data.get('mobile', ''),
            'email': patient_data.get('email', ''),
            'doctor': patient_data.get('doctor', ''),
            'notes': patient_data.get('notes', ''),
            'mri_image_path': patient_data.get('mri_image_path', ''),
            'analysis_result': str(patient_data.get('analysis_result', '')),
            'report_path': patient_data.get('report_path', ''),
            'date_created': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Append the new record
        df = pd.concat([df, pd.DataFrame([new_record])], ignore_index=True)
        
        # Save back to Excel
        with pd.ExcelWriter(PATIENT_RECORDS_FILE, engine='openpyxl') as writer:
            df.to_excel(writer, index=False)
            
        logger.info(f"Saved patient data with ID: {patient_id}")
        return patient_id
        
    except Exception as e:
        logger.error(f"Error saving patient data: {e}")
        raise

def get_patient_records():
    """
    Get all patient records from the Excel file
    
    Returns:
        list: List of patient records as dictionaries
    """
    try:
        # Initialize Excel file if it doesn't exist
        initialize_excel_file()
        
        # Read the Excel file
        df = pd.read_excel(PATIENT_RECORDS_FILE)
        
        # Convert to list of dictionaries
        records = df.to_dict('records')
        
        return records
    except Exception as e:
        logger.error(f"Error retrieving patient records: {e}")
        return []

def get_patient_by_id(patient_id):
    """
    Get a specific patient record by ID
    
    Args:
        patient_id (str): The ID of the patient to retrieve
        
    Returns:
        dict: Patient record or None if not found
    """
    try:
        # Initialize Excel file if it doesn't exist
        initialize_excel_file()
        
        # Read the Excel file
        df = pd.read_excel(PATIENT_RECORDS_FILE)
        
        # Find the patient with the given ID
        patient = df[df['id'] == patient_id]
        
        if len(patient) > 0:
            return patient.iloc[0].to_dict()
        else:
            return None
    except Exception as e:
        logger.error(f"Error retrieving patient by ID: {e}")
        return None

def update_patient_report_path(patient_id, report_path):
    """
    Update the report path for a patient
    
    Args:
        patient_id (str): The ID of the patient to update
        report_path (str): The path to the generated report
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Initialize Excel file if it doesn't exist
        initialize_excel_file()
        
        # Read the Excel file
        df = pd.read_excel(PATIENT_RECORDS_FILE)
        
        # Find the patient with the given ID
        mask = df['id'] == patient_id
        if mask.any():
            df.loc[mask, 'report_path'] = report_path
            
            # Save back to Excel
            with pd.ExcelWriter(PATIENT_RECORDS_FILE, engine='openpyxl') as writer:
                df.to_excel(writer, index=False)
                
            logger.info(f"Updated report path for patient ID: {patient_id}")
            return True
        else:
            logger.warning(f"Patient ID not found: {patient_id}")
            return False
    except Exception as e:
        logger.error(f"Error updating patient report path: {e}")
        return False
