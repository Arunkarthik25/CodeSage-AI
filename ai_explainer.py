import json
import urllib.request
import urllib.error

def explain_finding(finding):
    url = "http://localhost:11434/api/generate"

    prompt = f"""
    You are a Python code security expert.

    Explain this security warning in simple English.
    Tell the user:
    1. What the problem means.
    2. Why it is dangerous.
    3. How to fix it.

    Security warning: {finding}
    """

    data = {
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    }

    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result.get("response", "No explanation received.")

    except Exception as error:
        return f"AI explanation error: {error}"