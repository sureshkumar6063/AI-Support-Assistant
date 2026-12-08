
import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/generate"

def ask_ai(question):
    payload = {
        "model": "llama3.2:3b",
        "prompt": question,
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["response"]

    except urllib.error.URLError as error:
        return f"Connection error: {error}"

    except Exception as error:
        return f"Unexpected error: {error}"


print("===================================")
print("       AI SUPPORT ASSISTANT")
print("===================================")

question = """
A user cannot log in to an enterprise SaaS application.
The application returns HTTP 504.
Explain possible causes and L2 troubleshooting steps.
"""

print("\nQuestion:", question)
print("\nAI is analysing the issue...\n")

answer = ask_ai(question)

print("AI SUPPORT ANALYSIS:")
print(answer)
