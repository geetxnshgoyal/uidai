# Aadhaar Enrolment Analysis & Reporting

## Overview
This project analyzes Aadhaar enrolment and update datasets to uncover societal trends, patterns, and anomalies. It generates a comprehensive PDF report suitable for the UIDAI Hackathon 2026.

## Datasets
The project processes CSV data from three categories:
- **Biometric Updates**: `api_data_aadhar_biometric/`
- **Demographic Updates**: `api_data_aadhar_demographic/`
- **Enrolment Records**: `api_data_aadhar_enrolment/`

## Solution Components
-   `analyze_aadhaar.py`: Performs data aggregation, cleaning, statistical analysis, and visualization.
-   `generate_report.py`: Generates the final "Aadhaar_Hackathon_Report.pdf" using analysis results.

## Setup & Usage

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run Analysis**:
    ```bash
    python analyze_aadhaar.py
    ```
    This generates `summary.csv`, `anomalies.csv`, and `trend_plot.png` in the `analysis_output/` folder.

3.  **Generate Report**:
    ```bash
    python generate_report.py
    ```
    The final report will be available at `analysis_output/Aadhaar_Hackathon_Report.pdf`.

## Deliverables
-   Source Code (`analyze_aadhaar.py`, `generate_report.py`)
-   PDF Report (`analysis_output/Aadhaar_Hackathon_Report.pdf`)
-   Analysis Data (`summary.csv`, `anomalies.csv`, `trend_plot.png`)
