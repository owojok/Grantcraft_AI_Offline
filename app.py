# app.py
import argparse
from src.grant_analyzer import analyze_and_generate_report

def main():
    parser = argparse.ArgumentParser(description="Analyze a grant proposal.")
    parser.add_argument("file_path", help="The path to the grant proposal file.")
    args = parser.parse_args()

    analyze_and_generate_report(args.file_path)

if __name__ == "__main__":
    main()
