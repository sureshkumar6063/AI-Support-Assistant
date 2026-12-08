
import json
import re
import urllib.request
import urllib.error
from pathlib import Path
from collections import Counter
from datetime import datetime

LOG_FILE = Path("sample_logs.txt")
REPORT_DIR = Path("reports")

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def read_logs():
    if not LOG_FILE.exists():
        raise FileNotFoundError("sample_logs.txt was not found.")

    with LOG_FILE.open("r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def analyse_logs(logs):
    errors = []
    warnings = []

    for line in logs:
        upper_line = line.upper()

        if "ERROR" in upper_line:
            errors.append(line)
        elif "WARN" in upper_line:
            warnings.append(line)

    # Remove timestamps and log levels to identify
    # recurring error messages.
    messages = []

    for error in errors:
        message = re.sub(
            r"^\S+\s+\S+\s+ERROR\s+",
            "",
            error,
            flags=re.IGNORECASE
        )
        messages.append(message)

    recurring = Counter(messages)

    return errors, warnings, recurring


def ask_ollama(logs, errors, warnings, recurring):
    prompt = f"""
You are an experienced L2 Application Support Engineer.

Analyse the following fictional application logs.

TOTAL LOG ENTRIES: {len(logs)}
ERROR COUNT: {len(errors)}
WARNING COUNT: {len(warnings)}

ERROR DETAILS:
{chr(10).join(errors)}

WARNING DETAILS:
{chr(10).join(warnings)}

RECURRING ERRORS:
{recurring}

Prepare an investigation report with these sections:

1. Incident summary
2. Observed errors and warnings
3. Three possible causes
4. Step-by-step L2 troubleshooting
5. Useful Linux commands for investigation
6. Additional information to request from the DBA or development team
7. Recommended next actions

Important:
- Separate observed facts from possible causes.
- Do not claim a root cause is confirmed unless the logs prove it.
- Do not invent missing log information.
- Do not execute commands or make changes to any system.
- Mark recommendations that require DBA or engineering confirmation.
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=240) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["response"]


def save_report(report):
    REPORT_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = REPORT_DIR / f"incident_report_{timestamp}.txt"

    report_file.write_text(report, encoding="utf-8")

    return report_file


def main():
    print("\n========== AI SUPPORT ASSISTANT ==========")

    try:
        logs = read_logs()

        errors, warnings, recurring = analyse_logs(logs)

        print("\nLOCAL LOG ANALYSIS")
        print("Total entries:", len(logs))
        print("Errors:", len(errors))
        print("Warnings:", len(warnings))

        print("\nRecurring errors:")
        for message, count in recurring.most_common():
            print(f"{message}: {count} occurrence(s)")

        print("\nSending logs to local AI model...")
        report = ask_ollama(logs, errors, warnings, recurring)

        print("\n========== AI INVESTIGATION REPORT ==========")
        print(report)

        report_file = save_report(report)

        print("\nReport saved successfully:")
        print(report_file.resolve())

    except FileNotFoundError as error:
        print("File error:", error)

    except urllib.error.URLError as error:
        print("Could not connect to Ollama:", error)

    except Exception as error:
        print("Unexpected error:", error)


if __name__ == "__main__":
    main()
