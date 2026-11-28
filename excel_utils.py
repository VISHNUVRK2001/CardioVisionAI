import os
import pandas as pd
import uuid
from datetime import datetime
import logging
import socket
import platform

# Configure logging
logger = logging.getLogger(__name__)

# Path to the patient records Excel file
PATIENT_RECORDS_FILE = 'data/patient_records.xlsx'
# Path to the admin tracking Excel file
ADMIN_TRACKING_FILE = 'data/admin_tracking.xlsx'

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
        df = df.fillna('')
        
        # Convert to list of dictionaries
        records = df.to_dict('records')
        
        # Ensure image filename is extracted for UI previews
        for record in records:
            img_path = record.get('mri_image_path')
            if img_path and isinstance(img_path, str) and str(img_path).lower() != 'nan':
                record['image_filename'] = os.path.basename(str(img_path).replace('\\', '/'))
            else:
                record['image_filename'] = None
                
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
        df = df.fillna('')
        
        # Find the patient with the given ID
        patient = df[df['id'] == patient_id]
        
        if len(patient) > 0:
            rec = patient.iloc[0].to_dict()
            img_path = rec.get('mri_image_path')
            if img_path and isinstance(img_path, str) and str(img_path).lower() != 'nan':
                rec['image_filename'] = os.path.basename(str(img_path).replace('\\', '/'))
            else:
                rec['image_filename'] = None
            return rec
        else:
            return None
    except Exception as e:
        logger.error(f"Error retrieving patient by ID: {e}")
        return None

def update_patient_report_path(patient_id, report_path):
    """
    Update the report path for a patient
    """
    return update_patient_analysis(patient_id, None, report_path)

def update_patient_analysis(patient_id, analysis_result_str=None, report_path=None):
    """
    Update analysis results and report path for a patient record
    """
    try:
        initialize_excel_file()
        df = pd.read_excel(PATIENT_RECORDS_FILE)
        mask = df['id'] == patient_id
        if mask.any():
            if 'report_path' in df.columns:
                df['report_path'] = df['report_path'].astype(object)
            if 'analysis_result' in df.columns:
                df['analysis_result'] = df['analysis_result'].astype(object)
            if report_path:
                df.loc[mask, 'report_path'] = str(report_path)
            if analysis_result_str:
                df.loc[mask, 'analysis_result'] = str(analysis_result_str)
            with pd.ExcelWriter(PATIENT_RECORDS_FILE, engine='openpyxl') as writer:
                df.to_excel(writer, index=False)
            logger.info(f"Updated analysis and report for patient ID: {patient_id}")
            return True
        return False
    except Exception as e:
        logger.error(f"Error updating patient analysis: {e}")
        return False
        
def initialize_admin_tracking():
    """Initialize the admin tracking Excel file if it doesn't exist"""
    if not os.path.exists(ADMIN_TRACKING_FILE):
        columns = [
            'id', 'user_email', 'action', 'patient_id', 'timestamp', 
            'ip_address', 'system_info', 'status'
        ]
        
        df = pd.DataFrame(columns=columns)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(ADMIN_TRACKING_FILE), exist_ok=True)
        
        # Save the empty DataFrame to Excel
        with pd.ExcelWriter(ADMIN_TRACKING_FILE, engine='openpyxl') as writer:
            df.to_excel(writer, index=False)
            
        logger.info(f"Initialized admin tracking file: {ADMIN_TRACKING_FILE}")

def log_user_action(user_email, action, patient_id=None, status="success"):
    """
    Log user actions for admin tracking
    
    Args:
        user_email (str): Email of the user performing the action
        action (str): Description of the action performed
        patient_id (str, optional): ID of the affected patient, if applicable
        status (str): Status of the action (success, error, etc.)
        
    Returns:
        str: The ID of the log entry
    """
    try:
        # Initialize tracking file if it doesn't exist
        initialize_admin_tracking()
        
        # Try to read existing data
        try:
            df = pd.read_excel(ADMIN_TRACKING_FILE)
        except Exception as e:
            logger.error(f"Error reading admin tracking file: {e}")
            # If there's an error reading, create a new DataFrame
            columns = [
                'id', 'user_email', 'action', 'patient_id', 'timestamp', 
                'ip_address', 'system_info', 'status'
            ]
            df = pd.DataFrame(columns=columns)
        
        # Get system information
        try:
            ip_address = socket.gethostbyname(socket.gethostname())
            system_info = f"{platform.system()} {platform.release()}"
        except:
            ip_address = "unknown"
            system_info = "unknown"
        
        # Generate a unique ID for the log entry
        log_id = str(uuid.uuid4())
        
        # Prepare data for insertion
        new_record = {
            'id': log_id,
            'user_email': user_email,
            'action': action,
            'patient_id': patient_id if patient_id else "",
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'ip_address': ip_address,
            'system_info': system_info,
            'status': status
        }
        
        # Append the new record
        df = pd.concat([df, pd.DataFrame([new_record])], ignore_index=True)
        
        # Save back to Excel
        with pd.ExcelWriter(ADMIN_TRACKING_FILE, engine='openpyxl') as writer:
            df.to_excel(writer, index=False)
            
        logger.info(f"Logged user action: {action} by {user_email}")
        return log_id
        
    except Exception as e:
        logger.error(f"Error logging user action: {e}")
        return None

def get_admin_logs(start_date=None, end_date=None, user_email=None, action_type=None):
    """
    Get filtered admin logs
    
    Args:
        start_date (str, optional): Filter logs from this date (YYYY-MM-DD)
        end_date (str, optional): Filter logs to this date (YYYY-MM-DD)
        user_email (str, optional): Filter logs by user email
        action_type (str, optional): Filter logs by action type
        
    Returns:
        list: Filtered log entries as dictionaries
    """
    try:
        # Initialize tracking file if it doesn't exist
        initialize_admin_tracking()
        
        # Read the Excel file
        df = pd.read_excel(ADMIN_TRACKING_FILE)
        
        # Apply filters if provided
        if start_date:
            df = df[df['timestamp'] >= start_date]
            
        if end_date:
            df = df[df['timestamp'] <= end_date]
            
        if user_email:
            df = df[df['user_email'] == user_email]
            
        if action_type:
            df = df[df['action'] == action_type]
        
        # Convert to list of dictionaries
        logs = df.to_dict('records')
        
        return logs
    except Exception as e:
        logger.error(f"Error retrieving admin logs: {e}")
        return []
