import os
from flask import Flask, request, render_template, send_file
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
import joblib
from fpdf import FPDF
from datetime import datetime

app = Flask(__name__)

# Load pre-trained models
SUPERVISED_MODEL_PATH = "models/supervised_model.pkl"
ANOMALY_MODEL_PATH = "models/anomaly_detector.pkl"

supervised_model = joblib.load(SUPERVISED_MODEL_PATH)
anomaly_model = joblib.load(ANOMALY_MODEL_PATH)

# Define the upload folder
UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

REPORT_FOLDER = "reports"
if not os.path.exists(REPORT_FOLDER):
    os.makedirs(REPORT_FOLDER)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def preprocess_uploaded_data(file_path):
    """
    Preprocess the uploaded test dataset.
    """
    print(f"Preprocessing uploaded file: {file_path}")
    df = pd.read_csv(file_path)

    # Strip whitespace from column names
    df.columns = df.columns.str.strip()

    # Check if 'Label' column exists
    if 'Label' in df.columns:
        df = df.drop('Label', axis=1)  # Drop the Label column if present

    # Handle missing and infinite values
    df = df.replace([np.inf, -np.inf], np.nan).dropna()

    # Normalize the numeric columns
    scaler = MinMaxScaler()
    scaled_features = scaler.fit_transform(df)
    df_scaled = pd.DataFrame(scaled_features, columns=df.columns)

    return df_scaled


def generate_pdf_report(results, output_file):
    """
    Generate a detailed PDF report for the results.
    """
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Add title
    pdf.set_font("Arial", size=16, style="B")
    pdf.cell(200, 10, "Network Security Analysis Report", ln=True, align="C")

    # Add timestamp
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True, align="C")

    # Add table header
    pdf.ln(10)
    pdf.cell(40, 10, "Index", border=1, align="C")
    pdf.cell(70, 10, "Prediction", border=1, align="C")
    pdf.cell(70, 10, "Details", border=1, align="C")
    pdf.ln()

    # Add results
    for idx, (pred, detail) in enumerate(results):
        pdf.cell(40, 10, str(idx + 1), border=1)
        pdf.cell(70, 10, pred, border=1)
        pdf.cell(70, 10, detail, border=1)
        pdf.ln()

    pdf.output(output_file)
    print(f"Report saved to {output_file}")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "file" not in request.files:
            return "No file part", 400

        file = request.files["file"]
        if file.filename == "":
            return "No selected file", 400

        # Save uploaded file
        file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(file_path)

        # Preprocess and predict
        try:
            processed_data = preprocess_uploaded_data(file_path)

            # Supervised model predictions
            predictions = supervised_model.predict(processed_data)
            detailed_results = []
            for idx, pred in enumerate(predictions):
                if pred == 1:
                    detailed_results.append(("Attack Detected", "Malicious traffic identified"))
                else:
                    detailed_results.append(("Normal", "No threat detected"))

            # Generate PDF report
            report_path = os.path.join(
                REPORT_FOLDER, f"network_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            )
            generate_pdf_report(detailed_results, report_path)

            return send_file(report_path, as_attachment=True)
        except Exception as e:
            return f"Error processing file: {e}", 500

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
