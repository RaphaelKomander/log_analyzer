import os
import sys
from analyzer import generate_audit_report

def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    #print(base_dir, '[ base_dir ]')
    raw_logs_dir = os.path.join(base_dir, "raw_logs")
    #print(raw_logs_dir, '[ raw_logs_dir ]')
    output_dir = os.path.join(base_dir, "output")
    #print(output_dir, '[ output_dir ]')
    report_path = os.path.join(output_dir, "audit_report.json")
    #print(report_path, '[ report_path ]')

    os.makedirs(output_dir, exist_ok=True)
    generate_audit_report(raw_logs_dir, report_path)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nAudit aborted by user.")
        sys.exit(0)