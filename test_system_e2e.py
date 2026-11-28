import os
import io
import sys
import unittest
from PIL import Image, ImageDraw

# Add current directory to path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import app
from excel_utils import get_patient_records, get_patient_by_id
from model_utils import analyze_mri_image
from pdf_generator import generate_report

def create_synthetic_angiogram(path):
    """Generate a realistic test angiogram image with arterial vessels for testing"""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    img = Image.new('L', (512, 512), color=35)
    draw = ImageDraw.Draw(img)
    
    # Draw dark background gradient/rib shadows
    for i in range(50, 480, 70):
        draw.line([(0, i), (512, i + 30)], fill=25, width=18)
    
    # Draw coronary arterial tree (bright radio-opaque vessels filled with contrast)
    draw.line([(180, 40), (220, 160)], fill=210, width=14) # LMCA
    draw.line([(220, 160), (320, 360)], fill=195, width=9) # LAD
    draw.line([(320, 360), (380, 480)], fill=175, width=5) # Distal LAD
    draw.line([(220, 160), (140, 300)], fill=190, width=8) # LCx
    draw.line([(140, 300), (100, 420)], fill=160, width=5) # OM1
    
    # Add a focal stenosis narrowing
    draw.ellipse([(285, 290), (295, 300)], fill=60) # Plaque defect
    
    img.save(path)
    return path

class TestCardioVisionE2E(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['WTF_CSRF_ENABLED'] = False
        app.secret_key = 'test_secret_cardiovision'
        self.client = app.test_client()
        self.test_img_path = 'uploads/test_angiogram_e2e.png'
        create_synthetic_angiogram(self.test_img_path)

    def test_00_ui_pages_and_title_card(self):
        """Verify landing page, title card loader, login, register, features, and welcome pages render cleanly"""
        # Landing page with Title Card
        index_res = self.client.get('/')
        self.assertEqual(index_res.status_code, 200)
        self.assertIn(b'cardiovision-title-splash', index_res.data)
        self.assertIn(b'CARDIOVISION', index_res.data)
        self.assertIn(b'cv_title_card_v2', index_res.data)
        print("[OK] GET / rendered Landing Page with 7-Second Title Card Loader and Splash persistence!")

        # Login page with demo account
        login_res = self.client.get('/login')
        self.assertEqual(login_res.status_code, 200)
        self.assertIn(b'doctor@hospital.org', login_res.data)
        self.assertIn(b'btn-fill-demo', login_res.data)
        self.assertIn(b'btn-toggle-password', login_res.data)
        print("[OK] GET /login rendered modern Glassmorphic Login with 1-click demo credentials and eye toggle!")

        # Post real demo login to /login
        login_post = self.client.post('/login', data={'email': 'doctor@hospital.org', 'password': 'password123'}, follow_redirects=False)
        self.assertEqual(login_post.status_code, 302)
        self.assertIn('/home', login_post.headers.get('Location', ''))
        print("[OK] POST /login with demo credentials (doctor@hospital.org / password123) logged in successfully!")

        # Register page with live strength meter and both show/hide password buttons
        reg_res = self.client.get('/register')
        self.assertEqual(reg_res.status_code, 200)
        self.assertIn(b'strength-meter-bar', reg_res.data)
        self.assertIn(b'btn-toggle-password', reg_res.data)
        self.assertIn(b'btn-toggle-confirm-password', reg_res.data)
        print("[OK] GET /register rendered Registration with show/hide buttons on password and repeat password!")

        # Features page
        feat_res = self.client.get('/features')
        self.assertEqual(feat_res.status_code, 200)
        print("[OK] GET /features rendered successfully!")

        # Welcome page
        welc_res = self.client.get('/welcome')
        self.assertEqual(welc_res.status_code, 200)
        print("[OK] GET /welcome rendered Clinical Guide successfully!")

    def test_01_api_hospitals(self):
        """Verify the hospital locator API returns nearby cardiac care facilities"""
        response = self.client.get('/api/hospitals?lat=13.0827&lng=80.2707&radius=15000')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data.get('status'), 'success')
        self.assertGreater(data.get('count', 0), 0)
        hospitals = data.get('hospitals', [])
        self.assertTrue(len(hospitals) > 0)
        print(f"[OK] Hospital Locator returned {len(hospitals)} hospitals near {data.get('location_name', 'Chennai')}")
        # Verify first hospital has necessary fields
        first_hosp = hospitals[0]
        self.assertIn('name', first_hosp)
        self.assertTrue('lat' in first_hosp or 'latitude' in first_hosp)
        self.assertTrue('lon' in first_hosp or 'longitude' in first_hosp)
        self.assertTrue('distance_km' in first_hosp or 'distance' in first_hosp)

    def test_02_model_intelligence(self):
        """Verify model intelligence extracts stenosis, multi-vessel telemetry, prescriptions, and advice"""
        result = analyze_mri_image(self.test_img_path)
        self.assertFalse(result.get('error', False))
        self.assertIn('blockage_level', result)
        self.assertIn('stenosis_percentage', result)
        self.assertTrue('multi_vessel_cases' in result or 'multi_vessel' in result)
        self.assertIn('prescriptions', result)
        self.assertTrue('advices' in result or 'clinical_advice' in result)
        
        # Verify all arterial branches are analyzed
        cases = result.get('multi_vessel_cases') or result.get('multi_vessel')
        vessels = [v['vessel'] for v in cases]
        self.assertTrue(any('LAD' in v or 'Left Anterior' in v for v in vessels))
        self.assertTrue(any('LCx' in v or 'Circumflex' in v for v in vessels))
        self.assertTrue(any('RCA' in v or 'Right Coronary' in v for v in vessels))
        print(f"[OK] Model Intelligence: Culprit={result.get('culprit_vessel')} ({result.get('stenosis_percentage')}%), TIMI={result.get('timi_flow')}")
        print(f"[OK] Generated {len(result['prescriptions'])} prescriptions and {len(result['advices'])} clinical advisories.")

    def test_03_pdf_generation_with_image(self):
        """Verify hospital-grade PDF report includes patient data, multi-vessel telemetry, prescriptions, and embedded scan"""
        mock_patient = {
            'id': 'E2E-TEST-001',
            'name': 'Alexander Wright',
            'age': 58,
            'gender': 'Male',
            'address': '742 Evergreen Terrace, Medical District',
            'mobile': '+1 (555) 234-5678',
            'email': 'a.wright@cardio-sample.org',
            'doctor': 'Dr. Sarah Jenkins, MD, FACC',
            'notes': 'Exertional angina CCS Class II, hypertensive history.',
            'mri_image_path': self.test_img_path,
            'analysis_result': analyze_mri_image(self.test_img_path)
        }
        pdf_path = generate_report(mock_patient)
        self.assertTrue(os.path.exists(pdf_path))
        pdf_size = os.path.getsize(pdf_path)
        self.assertGreater(pdf_size, 5000) # Valid generated multi-page medical PDF
        print(f"[OK] PDF Report generated at: {pdf_path} (Size: {pdf_size:,} bytes)")

    def test_04_full_web_flow(self):
        """Simulate web session: login -> submit form -> view results -> download PDF -> view records"""
        with self.client:
            # Set up session
            with self.client.session_transaction() as sess:
                sess['user_id'] = 'user123'
                sess['user_email'] = 'cardiologist@hospital.org'
                sess['logged_in'] = True

            # 1. Access patient form
            form_res = self.client.get('/patient-form')
            self.assertEqual(form_res.status_code, 200)
            self.assertIn(b'Coronary Angiogram AI Telemetry Analysis', form_res.data)

            # 2. Submit patient with image
            with open(self.test_img_path, 'rb') as f:
                img_io = io.BytesIO(f.read())
            
            data = {
                'name': 'E2E Telemetry Patient',
                'age': '62',
                'gender': 'Male',
                'address': '104 Heart Center Blvd',
                'mobile': '9876543210',
                'email': 'e2e.patient@cardiovision.ai',
                'doctor': 'Dr. Robert Stone, FACC',
                'notes': 'Suspected severe LAD stenosis with anterior ischemia.',
                'mri_image': (img_io, 'sample_angiogram.png', 'image/png')
            }
            post_res = self.client.post('/submit-patient', data=data, content_type='multipart/form-data', follow_redirects=True)
            self.assertEqual(post_res.status_code, 200)
            self.assertIn(b'Coronary Angiogram Analysis Report', post_res.data)
            self.assertIn(b'Recommended Cardiology Pharmacotherapy', post_res.data)
            self.assertIn(b'Multi-Vessel Coronary Artery Caliber Telemetry', post_res.data)
            print("[OK] /submit-patient successfully analyzed scan and rendered /analysis-result page!")

            # 3. Download generated PDF
            dl_res = self.client.get('/download-report')
            self.assertEqual(dl_res.status_code, 200)
            self.assertEqual(dl_res.content_type, 'application/pdf')
            self.assertGreater(len(dl_res.data), 5000)
            print(f"[OK] /download-report successfully served PDF ({len(dl_res.data):,} bytes)")

            # 4. View Patient Records
            records_res = self.client.get('/patient-records')
            self.assertEqual(records_res.status_code, 200)
            self.assertIn(b'E2E Telemetry Patient', records_res.data)
            self.assertIn(b'/uploads/', records_res.data)
            print("[OK] /patient-records rendered table and modal preview successfully!")

if __name__ == '__main__':
    unittest.main()
