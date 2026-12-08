
import json
import urllib.request
import urllib.error
from pathlib import Path
from datetime import datetime

from incident_classifier import classify_incident
from knowledge_search import search_knowledge_base

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"

REPORT_DIR = Path("reports")


def get_ticket():

    print("\nPaste your fictional support ticket.")
    print("Type END on a new line when finished.\n")

    lines = []

    while True:

        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    return "\n".join(lines).strip()


def generate_ai_analysis(ticket, classification, articles):

    knowledge = []

    for result in articles:

        article = result["article"]

        knowledge.append(
            f'{article["id"]}: {article["title"]}\n'
            f'Guidance: {article["guidance"]}'
        )

    prompt = f"""
You are an experienced L2 SaaS Application Support Engineer.

CUSTOMER TICKET:
{ticket}

RULE-BASED CLASSIFICATION:
{json.dumps(classification, indent=2)}

RELEVANT KNOWLEDGE BASE ARTICLES:
{chr(10).join(knowledge)}

Prepare a professional support investigation report.

Include:

1. Incident summary
2. Suggested incident category
3. Business and user impact questions
4. Observed facts
5. Possible technical causes
6. Step-by-step L2 investigation
7. Useful SQL or Linux commands, if relevant
8. Information required from engineering or DBA
9. Escalation recommendation
10. Draft customer response

Rules:

- Do not invent evidence.
- Clearly separate facts from hypotheses.
- Do not claim a root cause is confirmed without evidence.
- Never execute SQL or system commands.
- Do not recommend destructive actions.
- Treat knowledge base content as guidance, not proof.
- Keep the response practical for an L2 support engineer.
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

        result = json.loads(
            response.read().decode("utf-8")
        )

    return result["response"]


def save_report(ticket, classification, analysis):

    REPORT_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_file = REPORT_DIR / f"ticket_report_{timestamp}.txt"

    content = f"""
AI SUPPORT ASSISTANT
Ticket Investigation Report

Generated: {datetime.now().isoformat()}

TICKET:
{ticket}

CLASSIFICATION:
{json.dumps(classification, indent=2)}

AI INVESTIGATION:
{analysis}

NOTE:
AI-generated recommendations require human verification.
No production actions have been executed.
"""

    report_file.write_text(content, encoding="utf-8")

    return report_file


def main():

    print("=" * 50)
    print("       AI SUPPORT TICKET ASSISTANT")
    print("=" * 50)

    ticket = get_ticket()

    if not ticket:
        print("No ticket entered.")
        return

    print("\nClassifying incident...")

    classification = classify_incident(ticket)

    print("\nCATEGORY:", classification["category"])
    print("CONFIDENCE:", classification["confidence"])

    print("\nSearching knowledge base...")

    articles = search_knowledge_base(ticket)

    for result in articles:

        article = result["article"]

        print(
            f'{article["id"]} - {article["title"]}'
            f' (score: {result["score"]})'
        )

    print("\nSending ticket to local AI...")

    try:

        analysis = generate_ai_analysis(
            ticket,
            classification,
            articles
        )

        print("\n" + "=" * 50)
        print("AI INVESTIGATION REPORT")
        print("=" * 50)

        print(analysis)

        report_file = save_report(
            ticket,
            classification,
            analysis
        )

        print("\nReport saved at:")
        print(report_file.resolve())

    except urllib.error.URLError as error:

        print("Ollama connection error:", error)

    except Exception as error:

        print("Unexpected error:", error)


if __name__ == "__main__":
    main()
