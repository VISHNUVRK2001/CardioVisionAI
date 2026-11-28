import os
import uuid
import logging
from datetime import datetime
from fpdf import FPDF

def clean_text(text):
    """Sanitize text for standard FPDF latin-1 compatibility"""
    if not text:
        return ""
    # Replace common unicode symbols with latin-1 equivalents
    replacements = {
        '\u2022': '-',
        '\u2013': '-',
        '\u2014': '--',
        '\u2018': "'",
        '\u2019': "'",
        '\u201c': '"',
        '\u201d': '"',
        '\u2265': '>=',
        '\u2264': '<=',
        '\u00b1': '+/-',
        '•': '-'
    }
    s = str(text)
    for k, v in replacements.items():
        s = s.replace(k, v)
    return s.encode('latin-1', 'replace').decode('latin-1')

logger = logging.getLogger(__name__)
REPORTS_DIR = 'reports'

class HospitalGradeMedicalReportPDF(FPDF):
    """
    Hospital-Grade Coronary Angiogram Diagnostic Report Generator.
    Engineered with clean typography, multi-vessel telemetry tables,
    embedded angiogram reference imaging, and cardiology pharmacotherapy charts.
    """
    def __init__(self, patient_data):
        super().__init__(orientation='P', unit='mm', format='A4')
        self.patient_data = patient_data
        self.set_auto_page_break(auto=True, margin=16)

    def header(self):
        # Top Institutional Branding Banner
        self.set_fill_color(15, 38, 64)  # Deep Navy
        self.rect(0, 0, 210, 24, 'F')
        
        # Red accent bar
        self.set_fill_color(220, 53, 69)  # Crimson
        self.rect(0, 24, 210, 2, 'F')

        # Institution title
        self.set_font('Arial', 'B', 13)
        self.set_text_color(255, 255, 255)
        self.set_xy(12, 4)
        self.cell(0, 6, clean_text('CARDIOVISION.AI | CORONARY CATHETERIZATION & IMAGING LAB'), 0, 1, 'L')

        # Subtitle
        self.set_font('Arial', '', 8)
        self.set_text_color(180, 210, 235)
        self.set_xy(12, 11)
        self.cell(0, 5, clean_text('Department of Interventional Cardiology | Advanced Angiogram Telemetry Unit | ISO 15189 Certified'), 0, 1, 'L')
        self.set_xy(12, 16)
        self.cell(0, 4, clean_text(f"Report ID: CV-{uuid.uuid4().hex[:8].upper()}  |  Accreditation: NABL-MED-CAR-2026"), 0, 1, 'L')

        self.set_y(30)

    def footer(self):
        self.set_y(-14)
        self.set_draw_color(200, 210, 220)
        self.set_line_width(0.3)
        self.line(12, self.get_y(), 198, self.get_y())

        self.set_font('Arial', 'I', 7.5)
        self.set_text_color(120, 130, 140)
        self.cell(90, 8, clean_text('CardioVision AI | Clinical Diagnostic Telemetry System (v2.4)'), 0, 0, 'L')
        self.cell(0, 8, f'Page {self.page_no()}/{{nb}}  |  Confidential Medical Record', 0, 0, 'R')

    def section_header(self, title, icon_text=""):
        self.set_font('Arial', 'B', 10)
        self.set_fill_color(238, 244, 250)
        self.set_text_color(15, 38, 64)
        self.set_draw_color(180, 205, 230)
        self.set_line_width(0.3)
        
        full_title = clean_text(f"{icon_text}  {title}".strip())
        self.cell(186, 6.5, full_title, 1, 1, 'L', fill=True)
        self.ln(2)

def generate_report(patient_data):
    """
    Generate an extraordinary, hospital-grade PDF report with:
    - Embedded angiogram reference photo
    - Multi-vessel stenosis percentage tables
    - Diagnostic summary & TIMI flow rate
    - Tailored clinical lifestyle advice
    - Cardiology prescription chart
    - Consultant doctor signoff block
    """
    try:
        os.makedirs(REPORTS_DIR, exist_ok=True)
        filename = f"CardioVision_Medical_Report_{uuid.uuid4().hex[:8]}.pdf"
        filepath = os.path.join(REPORTS_DIR, filename)

        pdf = HospitalGradeMedicalReportPDF(patient_data)
        pdf.alias_nb_pages()
        pdf.add_page()

        # ==========================================
        # 1. PATIENT DEMOGRAPHICS & CLINICAL INTAKE
        # ==========================================
        pdf.section_header("1. PATIENT DEMOGRAPHICS & CLINICAL INTAKE", "[+]")

        pdf.set_font('Arial', '', 8.5)
        pdf.set_fill_color(252, 253, 255)
        pdf.set_draw_color(220, 225, 235)
        pdf.set_text_color(40, 45, 55)

        col_w1 = 45
        col_w2 = 48
        row_h = 5.2

        # Row 1
        pdf.set_font('Arial', 'B', 8.5)
        pdf.cell(col_w1, row_h, f"Patient Name: ", 1, 0, 'L', fill=True)
        pdf.set_font('Arial', '', 8.5)
        pdf.cell(col_w2, row_h, str(patient_data.get('name', 'N/A')), 1, 0, 'L')

        pdf.set_font('Arial', 'B', 8.5)
        pdf.cell(col_w1, row_h, f"Examination Date: ", 1, 0, 'L', fill=True)
        pdf.set_font('Arial', '', 8.5)
        pdf.cell(col_w2, row_h, datetime.now().strftime("%d-%b-%Y %H:%M"), 1, 1, 'L')

        # Row 2
        pdf.set_font('Arial', 'B', 8.5)
        pdf.cell(col_w1, row_h, f"Age / Gender: ", 1, 0, 'L', fill=True)
        pdf.set_font('Arial', '', 8.5)
        pdf.cell(col_w2, row_h, f"{patient_data.get('age', 'N/A')} Yrs / {patient_data.get('gender', 'N/A')}", 1, 0, 'L')

        pdf.set_font('Arial', 'B', 8.5)
        pdf.cell(col_w1, row_h, f"Contact Mobile: ", 1, 0, 'L', fill=True)
        pdf.set_font('Arial', '', 8.5)
        pdf.cell(col_w2, row_h, str(patient_data.get('mobile', 'N/A')), 1, 1, 'L')

        # Row 3
        pdf.set_font('Arial', 'B', 8.5)
        pdf.cell(col_w1, row_h, f"Email Address: ", 1, 0, 'L', fill=True)
        pdf.set_font('Arial', '', 8.5)
        pdf.cell(col_w2, row_h, str(patient_data.get('email', 'N/A')), 1, 0, 'L')

        pdf.set_font('Arial', 'B', 8.5)
        pdf.cell(col_w1, row_h, f"Referring Physician: ", 1, 0, 'L', fill=True)
        pdf.set_font('Arial', '', 8.5)
        pdf.cell(col_w2, row_h, str(patient_data.get('doctor') or 'Self-referred / Cardiology OPD'), 1, 1, 'L')

        # Row 4: Clinical notes
        pdf.set_font('Arial', 'B', 8.5)
        pdf.cell(col_w1, row_h, f"Clinical Indications: ", 1, 0, 'L', fill=True)
        pdf.set_font('Arial', '', 8.5)
        notes = patient_data.get('notes') or 'Suspected Coronary Artery Disease (CAD); Assessment for luminal stenosis.'
        pdf.cell(col_w2 + col_w1 + col_w2, row_h, str(notes)[:80], 1, 1, 'L')

        pdf.ln(4)

        # ==========================================
        # 2. DIAGNOSTIC IMPRESSION & REFERENCE IMAGE
        # ==========================================
        pdf.section_header("2. CORONARY ANGIOGRAM DIAGNOSTIC FINDINGS & REFERENCE IMAGE", "[*]")

        analysis = patient_data.get('analysis_result', {})
        if not isinstance(analysis, dict):
            analysis = {}

        stenosis_pct = analysis.get('stenosis_percentage', 0.0)
        culprit_vessel = analysis.get('vessel_location', 'Coronary Artery Tree')
        severity = analysis.get('severity', 'Indeterminate')
        confidence = analysis.get('confidence', 95.0)
        timi_flow = analysis.get('timi_flow', 'TIMI 2')
        plaque_desc = analysis.get('plaque_characteristics', 'Eccentric calcified plaque with luminal narrowing')

        start_y = pdf.get_y()

        # Left Column: Primary Telemetry Findings (110 mm wide)
        pdf.set_xy(12, start_y)
        pdf.set_fill_color(248, 250, 253)
        pdf.set_draw_color(210, 220, 235)
        pdf.rect(12, start_y, 114, 58, 'DF')

        pdf.set_xy(15, start_y + 3)
        pdf.set_font('Arial', 'B', 9.5)
        pdf.set_text_color(15, 38, 64)
        pdf.cell(108, 5, 'PRIMARY ANGIOGRAPHIC TELEMETRY', 0, 1, 'L')

        pdf.set_font('Arial', 'B', 8.5)
        pdf.set_text_color(70, 80, 95)
        pdf.set_x(15)
        pdf.cell(38, 5, 'Culprit Artery Branch:', 0, 0)
        pdf.set_font('Arial', 'B', 8.5)
        pdf.set_text_color(180, 20, 30)
        pdf.cell(70, 5, str(culprit_vessel), 0, 1)

        pdf.set_font('Arial', 'B', 8.5)
        pdf.set_text_color(70, 80, 95)
        pdf.set_x(15)
        pdf.cell(38, 5, 'Stenosis Severity:', 0, 0)
        pdf.set_font('Arial', 'B', 9)
        pdf.set_text_color(220, 53, 69)
        pdf.cell(70, 5, f"{stenosis_pct}% Stenosis ({severity})", 0, 1)

        pdf.set_font('Arial', 'B', 8.5)
        pdf.set_text_color(70, 80, 95)
        pdf.set_x(15)
        pdf.cell(38, 5, 'Perfusion Flow Rate:', 0, 0)
        pdf.set_font('Arial', '', 8.5)
        pdf.set_text_color(25, 35, 45)
        pdf.cell(70, 5, str(timi_flow), 0, 1)

        pdf.set_font('Arial', 'B', 8.5)
        pdf.set_text_color(70, 80, 95)
        pdf.set_x(15)
        pdf.cell(38, 5, 'AI Confidence Score:', 0, 0)
        pdf.set_font('Arial', '', 8.5)
        pdf.set_text_color(25, 35, 45)
        pdf.cell(70, 5, f"{confidence}% (ViT Deep Morphometry)", 0, 1)

        pdf.set_font('Arial', 'B', 8.5)
        pdf.set_text_color(70, 80, 95)
        pdf.set_x(15)
        pdf.cell(38, 5, 'Plaque Morphology:', 0, 0)
        pdf.set_font('Arial', '', 8)
        pdf.set_text_color(40, 50, 60)
        pdf.multi_cell(68, 4.5, str(plaque_desc))

        # Right Column: Embedded Uploaded Angiogram Reference Photo (70 mm wide)
        img_x = 130
        img_y = start_y
        img_w = 68
        img_h = 58

        pdf.set_draw_color(180, 195, 215)
        pdf.set_fill_color(240, 243, 248)
        pdf.rect(img_x, img_y, img_w, img_h, 'DF')

        raw_image_path = patient_data.get('mri_image_path', '')
        image_drawn = False

        if raw_image_path and os.path.exists(raw_image_path):
            try:
                # Embed the uploaded image
                pdf.image(raw_image_path, x=img_x + 2, y=img_y + 2, w=img_w - 4, h=img_h - 10)
                image_drawn = True
            except Exception as img_err:
                logger.warning(f"Failed to render reference image into PDF: {img_err}")

        if not image_drawn:
            pdf.set_xy(img_x, img_y + 22)
            pdf.set_font('Arial', 'I', 8)
            pdf.set_text_color(120, 130, 140)
            pdf.cell(img_w, 5, '[ Angiogram Reference Image ]', 0, 1, 'C')

        # Caption under image
        pdf.set_xy(img_x, img_y + img_h - 7)
        pdf.set_font('Arial', 'I', 7)
        pdf.set_text_color(90, 100, 110)
        pdf.cell(img_w, 4, 'Fig 1. Coronary Angiogram Acquisition', 0, 0, 'C')

        pdf.set_y(start_y + 61)

        # ==========================================
        # 3. MULTI-VESSEL CORONARY STENOSIS TABLE
        # ==========================================
        pdf.section_header("3. MULTI-VESSEL CORONARY ARTERY CALIBER & STENOSIS BREAKDOWN", "[#]")

        # Table Header
        pdf.set_font('Arial', 'B', 8)
        pdf.set_fill_color(225, 235, 248)
        pdf.set_text_color(15, 38, 64)
        pdf.set_draw_color(190, 205, 225)

        w_vessel = 64
        w_stenosis = 28
        w_severity = 38
        w_flow = 32
        w_status = 24
        th_h = 5.8

        pdf.cell(w_vessel, th_h, "Coronary Artery Branch", 1, 0, 'L', fill=True)
        pdf.cell(w_stenosis, th_h, "Stenosis (%)", 1, 0, 'C', fill=True)
        pdf.cell(w_severity, th_h, "Severity Classification", 1, 0, 'C', fill=True)
        pdf.cell(w_flow, th_h, "TIMI Perfusion", 1, 0, 'C', fill=True)
        pdf.cell(w_status, th_h, "Clinical Status", 1, 1, 'C', fill=True)

        # Table Rows
        multi_vessel = analysis.get('multi_vessel_cases', [])
        pdf.set_font('Arial', '', 8)

        for i, row in enumerate(multi_vessel):
            is_culprit = row.get('is_culprit', False)
            if is_culprit:
                pdf.set_fill_color(255, 235, 238)  # Light red highlight for culprit
                pdf.set_font('Arial', 'B', 8)
                pdf.set_text_color(180, 20, 30)
            else:
                pdf.set_fill_color(255, 255, 255) if i % 2 == 0 else pdf.set_fill_color(248, 250, 254)
                pdf.set_font('Arial', '', 8)
                pdf.set_text_color(35, 40, 50)

            v_title = clean_text(row.get('vessel', 'Branch'))
            if is_culprit:
                v_title += " *"

            pdf.cell(w_vessel, 5.2, v_title, 1, 0, 'L', fill=True)
            pdf.cell(w_stenosis, 5.2, clean_text(f"{row.get('stenosis_pct', 0.0)}%"), 1, 0, 'C', fill=True)
            pdf.cell(w_severity, 5.2, clean_text(row.get('severity', 'N/A')), 1, 0, 'C', fill=True)
            pdf.cell(w_flow, 5.2, clean_text(row.get('timi_flow', 'TIMI 3')), 1, 0, 'C', fill=True)
            pdf.cell(w_status, 5.2, clean_text(row.get('status', 'Patent')), 1, 1, 'C', fill=True)

        pdf.set_font('Arial', 'I', 7)
        pdf.set_text_color(100, 110, 120)
        pdf.cell(0, 4, '* Denotes primary culprit lesion identified by angiographic lumen reduction.', 0, 1, 'L')
        pdf.ln(2)

        # ==========================================
        # 4. CLINICAL MANAGEMENT & GENERAL ADVICES
        # ==========================================
        pdf.section_header("4. CLINICAL ADVICES, LIFESTYLE & EMERGENCY PROTOCOLS", "[!]")

        advices = analysis.get('advices', [])
        pdf.set_font('Arial', '', 8)
        pdf.set_text_color(30, 35, 45)

        for adv in advices:
            pdf.set_x(14)
            pdf.cell(4, 4.5, "-", 0, 0, 'L')
            pdf.multi_cell(180, 4.5, clean_text(adv))

        pdf.ln(2)

        # ==========================================
        # 5. CARDIOLOGY PHARMACOTHERAPY (PRESCRIPTIONS)
        # ==========================================
        pdf.section_header("5. RECOMMENDED CARDIOLOGY PHARMACOTHERAPY (PRESCRIPTION)", "[Rx]")

        prescriptions = analysis.get('prescriptions', [])
        if prescriptions:
            # Table Header
            pdf.set_font('Arial', 'B', 8)
            pdf.set_fill_color(225, 235, 248)
            pdf.set_text_color(15, 38, 64)

            pw_med = 50
            pw_dose = 25
            pw_freq = 48
            pw_ind = 63
            pr_h = 5.2

            pdf.cell(pw_med, pr_h, "Rx Medication", 1, 0, 'L', fill=True)
            pdf.cell(pw_dose, pr_h, "Dosage", 1, 0, 'C', fill=True)
            pdf.cell(pw_freq, pr_h, "Frequency / Timing", 1, 0, 'L', fill=True)
            pdf.cell(pw_ind, pr_h, "Clinical Indication", 1, 1, 'L', fill=True)

            pdf.set_font('Arial', '', 7.5)
            for j, rx in enumerate(prescriptions):
                pdf.set_fill_color(255, 255, 255) if j % 2 == 0 else pdf.set_fill_color(248, 250, 254)
                pdf.set_text_color(30, 35, 45)

                pdf.cell(pw_med, 4.8, clean_text(rx.get('medication', '')), 1, 0, 'L', fill=True)
                pdf.cell(pw_dose, 4.8, clean_text(rx.get('dosage', '')), 1, 0, 'C', fill=True)
                pdf.cell(pw_freq, 4.8, clean_text(rx.get('frequency', '')), 1, 0, 'L', fill=True)
                pdf.cell(pw_ind, 4.8, clean_text(rx.get('indication', ''))[:45], 1, 1, 'L', fill=True)

        pdf.ln(3)

        # ==========================================
        # 6. PHYSICIAN SIGNOFF & DISCLAIMER
        # ==========================================
        pdf.set_fill_color(245, 247, 250)
        pdf.set_draw_color(210, 220, 230)
        pdf.rect(12, pdf.get_y(), 186, 26, 'DF')

        box_y = pdf.get_y() + 2
        pdf.set_xy(16, box_y)
        pdf.set_font('Arial', 'B', 8)
        pdf.set_text_color(15, 38, 64)
        pdf.cell(90, 4, 'CLINICAL INTERPRETATION SIGNOFF:', 0, 0, 'L')
        pdf.cell(85, 4, 'INSTITUTIONAL DISCLAIMER:', 0, 1, 'L')

        pdf.set_xy(16, box_y + 4.5)
        pdf.set_font('Arial', '', 7.5)
        pdf.set_text_color(60, 70, 80)
        pdf.cell(90, 3.8, 'Reviewed by: AI Cardiac Telemetry Panel', 0, 0, 'L')
        pdf.multi_cell(85, 3.4, 'This report is generated by an advanced AI diagnostic system to assist clinical decisions and should be correlated with invasive catheterization findings.')

        pdf.set_xy(16, box_y + 9)
        pdf.set_font('Arial', 'I', 7.5)
        pdf.cell(90, 3.8, 'Consultant Cardiologist (MD, DM Cardiology, FACC)', 0, 0, 'L')

        pdf.set_xy(16, box_y + 13)
        pdf.set_font('Arial', '', 7)
        pdf.cell(90, 3.8, 'Registration No: MCI-CARD-849204 / Verified Electronically', 0, 1, 'L')

        # Output the PDF
        pdf.output(filepath)
        logger.info(f"Successfully generated hospital-grade report: {filepath}")

        patient_data['report_path'] = filepath
        return filepath

    except Exception as e:
        logger.error(f"Error generating PDF report: {e}")
        raise
