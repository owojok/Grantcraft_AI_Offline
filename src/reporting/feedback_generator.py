# src/reporting/feedback_generator.py
import os
import datetime

def generate_feedback_report(file_path, feedback):
    """
    Generates a feedback report and saves it to a file.
    """
    output_file = os.path.join("outputs", "feedback_report.txt")
    os.makedirs("outputs", exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("GRANTCRAFT AI FEEDBACK REPORT\n")
        f.write("="*50 + "\n")
        f.write(f"File: {os.path.basename(file_path)}\n")
        f.write(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("\nFeedback:\n")
        for msg in feedback:
            f.write(msg + "\n")

    return output_file
