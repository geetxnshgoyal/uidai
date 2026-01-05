import os
import pandas as pd
from fpdf import FPDF
from datetime import datetime

OUTPUT_DIR = 'analysis_output'
PDF_PATH = os.path.join(OUTPUT_DIR, 'Aadhaar_Hackathon_Report.pdf')

class PDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(128, 128, 128)
            self.cell(0, 10, 'Aadhaar Enrolment Analysis Report', ln=True, align='R')
            self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def chapter_title(self, label):
        self.set_font('Helvetica', 'B', 16)
        self.set_text_color(0, 51, 102)  # Dark Blue
        self.cell(0, 10, label, ln=True, align='L')
        self.ln(4)
        # Add a colored line under the title
        self.set_draw_color(0, 51, 102)
        self.set_line_width(1)
        self.line(self.get_x(), self.get_y(), 200, self.get_y())
        self.ln(6)

    def chapter_body(self, text):
        self.set_font('Helvetica', '', 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(0, 6, text)
        self.ln()

    def add_table(self, df, col_widths=None):
        self.set_font('Helvetica', 'B', 10)
        self.set_fill_color(240, 240, 240)
        self.set_draw_color(180, 180, 180)
        self.set_line_width(0.3)
        self.set_text_color(0, 0, 0)
        
        # Determine column widths if not provided
        if not col_widths:
            col_widths = [190 / len(df.columns)] * len(df.columns)

        # Header
        for i, col_name in enumerate(df.columns):
            self.cell(col_widths[i], 8, str(col_name).capitalize(), border=1, fill=True, align='C')
        self.ln()

        # Rows
        self.set_font('Helvetica', '', 10)
        for _, row in df.iterrows():
            for i, item in enumerate(row):
                self.cell(col_widths[i], 8, str(item), border=1, align='C')
            self.ln()
        self.ln()

def create_title_page(pdf):
    pdf.add_page()
    pdf.set_y(60)
    pdf.set_font('Helvetica', 'B', 24)
    pdf.set_text_color(0, 51, 102)
    pdf.cell(0, 20, 'Unlocking Societal Trends in', ln=True, align='C')
    pdf.cell(0, 20, 'Aadhaar Enrolment and Updates', ln=True, align='C')
    
    pdf.ln(20)
    pdf.set_font('Helvetica', '', 14)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 10, 'UIDAI Hackathon 2026', ln=True, align='C')
    
    pdf.ln(10)
    pdf.set_font('Helvetica', 'I', 12)
    pdf.cell(0, 10, f'Generated on: {datetime.now().strftime("%B %d, %Y")}', ln=True, align='C')

def generate():
    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # --- Title Page ---
    create_title_page(pdf)

    # --- Problem Statement ---
    pdf.add_page()
    pdf.chapter_title('Problem Statement & Approach')
    problem_text = (
        "This project aims to analyze Aadhaar enrolment and update datasets to uncover meaningful "
        "societal trends, patterns, and potential anomalies. By leveraging statistical analysis "
        "and visualization, we provide actionable insights for decision-making and system improvements.\n\n"
        "Our approach involves data cleaning, temporal and regional aggregation, anomaly detection "
        "using statistical thresholds, and calculating growth indicators."
    )
    pdf.chapter_body(problem_text)

    # --- Methodlogy ---
    pdf.chapter_title('Methodology & Data')
    method_text = (
        "We utilized all available datasets from the project directories:\n"
        " - api_data_aadhar_biometric/ (All CSVs)\n"
        " - api_data_aadhar_demographic/ (All CSVs)\n"
        " - api_data_aadhar_enrolment/ (All CSVs)\n\n"
        "The analysis pipeline consists of:\n"
        "1.  Data Loading & Preprocessing: Aggregating multiple CSV files, parsing dates.\n"
        "2.  Descriptive Statistics: Computing basic counts and distributions.\n"
        "3.  Time-Series Analysis: Aggregating enrolments by day and week to identify trends.\n"
        "4.  Anomaly Detection: Using a 3-Sigma rule (Mean + 3*StdDev) to flag unusual activity.\n"
    )
    pdf.chapter_body(method_text)

    # --- Analysis Results ---
    pdf.chapter_title('Analysis & Visualization')
    
    # 1. Trend Plot
    plot_path = os.path.join(OUTPUT_DIR, 'trend_plot.png')
    if os.path.exists(plot_path):
        pdf.image(plot_path, x=15, w=180)
        pdf.ln(5)
        pdf.set_font('Helvetica', 'I', 9)
        pdf.cell(0, 5, 'Figure 1: Daily Enrolment Trend over Time', ln=True, align='C')
        pdf.ln(10)

    # 2. Summary Table
    summary_path = os.path.join(OUTPUT_DIR, 'summary.csv')
    if os.path.exists(summary_path):
        pdf.set_font('Helvetica', 'B', 12)
        pdf.set_text_color(0, 51, 102)
        pdf.cell(0, 8, 'Key Metrics', ln=True)
        pdf.ln(2)
        
        df_summary = pd.read_csv(summary_path)
        # Format the values for better readability
        def format_value(x):
            try:
                if '.' in str(x): # Float
                    return f"{float(x):.2f}"
                return str(x)
            except:
                return str(x)
        
        df_summary['value'] = df_summary['value'].apply(format_value)
        pdf.add_table(df_summary, col_widths=[95, 95])

    # 3. Anomalies
    anomalies_path = os.path.join(OUTPUT_DIR, 'anomalies.csv')
    if os.path.exists(anomalies_path):
        pdf.add_page()
        pdf.chapter_title('Detected Anomalies')
        
        df_anom = pd.read_csv(anomalies_path)
        if not df_anom.empty:
            pdf.chapter_body("The following dates showed unusually high enrolment activity (exceeding 3 standard deviations from the mean):")
            # Rename columns for display
            df_anom.columns = ['Date', 'Enrolment Count']
            # Format date just in case
            try:
                df_anom['Date'] = pd.to_datetime(df_anom['Date']).dt.strftime('%Y-%m-%d')
            except:
                pass
            
            pdf.add_table(df_anom, col_widths=[80, 60])
        else:
            pdf.chapter_body("No significant anomalies were detected based on the 3-sigma threshold.")

    # --- Code Reference ---
    pdf.chapter_title('Source Code')
    pdf.chapter_body(
        "The complete source code for this analysis is available in the project repository. "
        "Key scripts include:\n"
        "- analyze_aadhaar.py: Core logic for data processing and analysis.\n"
        "- generate_report.py: Script used to generate this PDF document."
    )

    pdf.output(PDF_PATH)
    print('Report generated successfully at', PDF_PATH)

if __name__ == '__main__':
    generate()
