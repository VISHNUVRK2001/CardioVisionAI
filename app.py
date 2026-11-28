import os
import logging
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session, send_file, jsonify
from werkzeug.utils import secure_filename
import uuid
from auth import login_required, validate_login, register_user, get_user
from map_utils import get_nearby_hospitals
from excel_utils import save_patient_data, get_patient_records, log_user_action, get_admin_logs, get_patient_by_id, update_patient_analysis
from pdf_generator import generate_report
from model_utils import analyze_mri_image
import os.path
import json

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
)

@app.before_request
def enforce_session_security():
    session.permanent = False

@app.context_processor
def inject_session_tab():
    # Only pop just_logged_in on actual template renders
    just_logged_in = session.pop('just_logged_in', False)
    return {
        'tab_token': session.get('tab_token'),
        'just_logged_in': just_logged_in
    }

# Ensure data directory exists
os.makedirs('data', exist_ok=True)
os.makedirs('uploads', exist_ok=True)
os.makedirs('reports', exist_ok=True)

# Create users.json if it doesn't exist
if not os.path.exists('data/users.json'):
    with open('data/users.json', 'w') as f:
        json.dump([], f)

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('home'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if validate_login(email, password):
            user = get_user(email)
            session.clear()
            session['user_id'] = user['id']
            session['user_email'] = user['email']
            session['tab_token'] = str(uuid.uuid4())
            session['just_logged_in'] = True
            session.permanent = False
            flash('Login successful!', 'success')
            
            # Log successful login
            log_user_action(email, "User login", status="success")
            
            return redirect(url_for('home'))
        else:
            # Log failed login attempt
            if email:  # Only log if email was provided
                log_user_action(email, "Failed login attempt", status="error")
                
            flash('Invalid email or password', 'danger')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validate inputs
        if not email or not password:
            flash('Email and password are required', 'danger')
        elif password != confirm_password:
            flash('Passwords do not match', 'danger')
        else:
            # Check if user already exists
            user = get_user(email)
            if user:
                flash('User with this email already exists', 'danger')
                # Log registration attempt for existing user
                log_user_action(email, "Failed registration - User already exists", status="error")
            else:
                # Register new user
                user_id = register_user(email, password)
                if user_id:
                    flash('Registration successful! Please login.', 'success')
                    # Log successful registration
                    log_user_action(email, "User registration", status="success")
                    return redirect(url_for('login'))
                else:
                    flash('Registration failed', 'danger')
                    # Log failed registration
                    log_user_action(email, "Failed registration", status="error")
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    # Log the logout action before clearing the session
    user_email = session.get('user_email')
    if user_email:
        log_user_action(user_email, "User logout", status="success")
    
    session.clear()
    
    reason = request.args.get('reason')
    next_page = request.args.get('next')
    
    if reason == 'tab_closed':
        flash('Session closed automatically when the tab was closed. Please log in again.', 'info')
    else:
        flash('You have been logged out', 'info')
        
    if next_page == 'index':
        return redirect(url_for('index'))
    return redirect(url_for('login'))

@app.route('/home')
@login_required
def home():
    # Get user location from request (browser geolocation or query)
    latitude = request.args.get('lat', 13.0827)
    longitude = request.args.get('lng', 80.2707)
    query = request.args.get('q', None)
    
    try:
        # Get nearby cardiac hospitals
        hospitals = get_nearby_hospitals(latitude, longitude, query=query)
        return render_template('home.html', hospitals=hospitals)
    except Exception as e:
        logger.error(f"Error fetching hospitals: {e}")
        flash('Error loading hospital data. Please try again later.', 'danger')
        return render_template('home.html', hospitals=[])

@app.route('/api/hospitals')
def api_hospitals():
    """API endpoint to get nearby cardiac hospitals as JSON"""
    query = request.args.get('q', default=None)
    radius = request.args.get('radius', default=10000, type=int)
    lat_val = request.args.get('lat')
    lng_val = request.args.get('lng', request.args.get('lon'))
    
    lat = float(lat_val) if lat_val is not None else None
    lng = float(lng_val) if lng_val is not None else None

    # If a textual search query is given, resolve it
    if query and query.strip():
        from map_utils import geocode_location
        geocoded = geocode_location(query)
        if geocoded:
            lat, lng, _ = geocoded

    if lat is None or lng is None:
        lat, lng = 13.0827, 80.2707

    try:
        from map_utils import reverse_geocode
        loc_info = reverse_geocode(lat, lng)
        hospitals = get_nearby_hospitals(lat, lng, radius=radius)
        return jsonify({
            'status': 'success',
            'latitude': lat,
            'longitude': lng,
            'location_name': loc_info.get('display_name', 'Detected Area'),
            'city': loc_info.get('city', 'Local Area'),
            'count': len(hospitals),
            'hospitals': hospitals
        })
    except Exception as e:
        logger.error(f"Error in api_hospitals: {e}")
        return jsonify({
            'status': 'error',
            'message': str(e),
            'hospitals': []
        }), 500

@app.route('/patient-form')
@login_required
def patient_form():
    return render_template('patient_form.html')

@app.route('/submit-patient', methods=['POST'])
@login_required
def submit_patient():
    if request.method == 'POST':
        patient_data = {
            'name': request.form.get('name'),
            'age': request.form.get('age'),
            'gender': request.form.get('gender'),
            'address': request.form.get('address'),
            'mobile': request.form.get('mobile'),
            'email': request.form.get('email'),
            'doctor': request.form.get('doctor', ''),
            'notes': request.form.get('notes', '')
        }
        
        # Validate required fields
        for key in ['name', 'age', 'gender', 'address', 'mobile', 'email']:
            if not patient_data[key]:
                flash(f'{key.capitalize()} is required', 'danger')
                return redirect(url_for('patient_form'))
        
        # Handle MRI image upload
        if 'mri_image' not in request.files:
            flash('No MRI image provided', 'danger')
            return redirect(url_for('patient_form'))
        
        mri_file = request.files['mri_image']
        if mri_file.filename == '':
            flash('No MRI image selected', 'danger')
            return redirect(url_for('patient_form'))
        
        # Save the MRI image
        filename = secure_filename(mri_file.filename)
        file_ext = os.path.splitext(filename)[1]
        unique_filename = f"{uuid.uuid4()}{file_ext}"
        filepath = os.path.join('uploads', unique_filename)
        mri_file.save(filepath)
        
        # Add the file path to patient data
        patient_data['mri_image_path'] = filepath
        
        # Save patient data to Excel
        patient_id = save_patient_data(patient_data)
        
        # Analyze the MRI image
        try:
            # Get analysis results which now includes error status
            analysis_result = analyze_mri_image(filepath)
            
            # Check if the analysis returned an error
            if analysis_result.get('error', False):
                # Display the specific error message from the analysis
                error_message = analysis_result.get('message', 'Invalid medical image. Please upload a proper MRI scan.')
                flash(error_message, 'danger')
                
                # Log the action
                log_user_action(
                    session.get('user_email', 'unknown'), 
                    f"Failed image analysis: {error_message}", 
                    patient_id=patient_id, 
                    status="error"
                )
                
                return redirect(url_for('patient_form'))
            
            # Add analysis result to patient data
            patient_data['analysis_result'] = analysis_result
            
            # Generate PDF report
            report_path = generate_report(patient_data)
            
            # Update Excel record with complete findings and report path
            analysis_summary = f"{analysis_result.get('blockage_level')} - {analysis_result.get('vessel_location')}"
            update_patient_analysis(patient_id, analysis_summary, report_path)
            
            # Store report path in session for download
            session['report_path'] = report_path
            session['analysis_data'] = {
                'patient': patient_data,
                'result': analysis_result,
                'image_path': filepath,
                'image_filename': unique_filename
            }
            
            # Log successful analysis
            log_user_action(
                session.get('user_email', 'unknown'), 
                "Completed MRI analysis", 
                patient_id=patient_id, 
                status="success"
            )
            
            return redirect(url_for('analysis_result'))
        except Exception as e:
            logger.error(f"Error analyzing MRI image: {e}")
            flash('Error analyzing MRI image. Please try again.', 'danger')
            
            # Log the error
            log_user_action(
                session.get('user_email', 'unknown'), 
                f"Error in image analysis: {str(e)}", 
                patient_id=patient_id, 
                status="error"
            )
            
            return redirect(url_for('patient_form'))

@app.route('/analysis-result')
@login_required
def analysis_result():
    if 'analysis_data' not in session:
        flash('No analysis data found. Please submit patient information first.', 'warning')
        return redirect(url_for('patient_form'))
    
    analysis_data = session['analysis_data']
    return render_template('analysis_result.html', data=analysis_data)

@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    """Serve uploaded medical scan images"""
    uploads_dir = os.path.abspath('uploads')
    return send_file(os.path.join(uploads_dir, filename))

@app.route('/download-report')
@login_required
def download_report():
    record_id = request.args.get('record_id')
    report_path = None
    
    if record_id:
        patient = get_patient_by_id(record_id)
        if patient and patient.get('report_path'):
            report_path = patient['report_path']
            
    if not report_path:
        report_path = session.get('report_path')
        
    if not report_path or not os.path.exists(report_path):
        flash('Medical report file not found. Please run a new analysis.', 'warning')
        return redirect(url_for('home'))
    
    filename = os.path.basename(report_path)
    user_email = session.get('user_email')
    if user_email:
        log_user_action(user_email, f"Downloaded report: {filename}")
        
    return send_file(report_path, as_attachment=True, download_name=filename)

@app.route('/patient-records')
@login_required
def patient_records():
    try:
        records = get_patient_records()
        # Log user action
        log_user_action(session.get('user_email'), "Viewed patient records")
        return render_template('patient_records.html', records=records)
    except Exception as e:
        logger.error(f"Error fetching patient records: {e}")
        flash('Error loading patient records. Please try again later.', 'danger')
        return render_template('patient_records.html', records=[])

@app.route('/admin/activity-logs')
@login_required
def admin_activity_logs():
    # Simple admin check (could be enhanced with proper roles)
    if not session.get('user_email') or not session.get('user_email').endswith('@admin.com'):
        flash('Admin access required', 'danger')
        return redirect(url_for('home'))
        
    # Get filter parameters from request
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    user = request.args.get('user')
    action = request.args.get('action')
    
    # Get logs with filters
    logs = get_admin_logs(start_date, end_date, user, action)
    
    # Log admin action
    log_user_action(session.get('user_email'), "Viewed admin logs")
    
    return render_template('admin_logs.html', logs=logs)

@app.route('/api/admin/logs')
@login_required
def api_admin_logs():
    # Simple admin check
    if not session.get('user_email') or not session.get('user_email').endswith('@admin.com'):
        return jsonify({'error': 'Admin access required'}), 403
        
    # Get filter parameters
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    user = request.args.get('user')
    action = request.args.get('action')
    
    # Get logs with filters
    logs = get_admin_logs(start_date, end_date, user, action)
    
    return jsonify({'logs': logs})

@app.after_request
def add_cache_headers(response):
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '-1'
    return response

@app.route('/welcome')
def welcome():
    """Welcome page with introduction to the software"""
    return render_template('welcome.html')

@app.route('/features')
def features():
    """Features page explaining the software capabilities"""
    return render_template('features.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
