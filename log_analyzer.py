
from pathlib import Path
from collections import Counter

LOG_FILE = Path("sample_logs.txt")

def read_logs():
    if not LOG_FILE.exists():
        print("Log file not found!")
        return []

    with LOG_FILE.open("r", encoding="utf-8") as file:
        return file.readlines()


def analyse_logs(logs):
    errors = []
    warnings = []

    for line in logs:
        if "ERROR" in line.upper():
            errors.append(line.strip())

        elif "WARN" in line.upper():
            warnings.append(line.strip())

    return errors, warnings


def main():
    logs = read_logs()

    if not logs:
        return

    errors, warnings = analyse_logs(logs)

    print("\n========== LOG ANALYSIS ==========")
    print("Total log entries:", len(logs))
    print("Total errors:", len(errors))
    print("Total warnings:", len(warnings))

    print("\nERROR DETAILS:")
    for error in errors:
        print(error)

    print("\nWARNING DETAILS:")
    for warning in warnings:
        print(warning)

    print("\n==================================")


if __name__ == "__main__":
    main()

