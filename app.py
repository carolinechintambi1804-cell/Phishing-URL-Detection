from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse
import re

app = Flask(__name__)

SUSPICIOUS_WORDS = {
    "login", "verify", "update", "secure", "account", "banking",
    "confirm", "password", "signin", "wallet", "payment"
}

def analyze_url(raw_url):
    url = raw_url.strip()
    if not url:
        return {"status": "error", "message": "Please enter a URL."}

    candidate = url if "://" in url else "http://" + url
    parsed = urlparse(candidate)
    host = parsed.hostname or ""

    if not host or "." not in host:
        return {"status": "error", "message": "Please enter a valid website URL."}

    reasons = []
    score = 0

    if parsed.scheme != "https":
        score += 1
        reasons.append("The URL does not use HTTPS.")

    if "@" in url:
        score += 2
        reasons.append("The URL contains an @ symbol, which can hide the real destination.")

    if re.match(r"^\d{1,3}(?:\.\d{1,3}){3}$", host):
        score += 2
        reasons.append("The website uses an IP address instead of a domain name.")

    if len(url) > 75:
        score += 1
        reasons.append("The URL is unusually long.")

    if host.count("-") >= 2:
        score += 1
        reasons.append("The domain contains several hyphens.")

    if sum(ch.isdigit() for ch in host) >= 4:
        score += 1
        reasons.append("The domain contains many numbers.")

    lowered = url.lower()
    found_words = sorted(word for word in SUSPICIOUS_WORDS if word in lowered)
    if found_words:
        score += 1
        reasons.append("It contains words often used in deceptive links: " + ", ".join(found_words) + ".")

    if score >= 3:
        verdict = "Potentially suspicious"
        level = "danger"
    elif score >= 1:
        verdict = "Use caution"
        level = "warning"
    else:
        verdict = "No obvious warning signs"
        level = "safe"

    if not reasons:
        reasons.append("No obvious warning signs were found by these basic checks.")

    return {
        "status": "success",
        "url": url,
        "verdict": verdict,
        "level": level,
        "score": score,
        "reasons": reasons,
        "note": "This is a basic educational checker, not a guarantee that a website is safe."
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    return jsonify(analyze_url(data.get("url", "")))

if __name__ == "__main__":
    app.run(debug=True)
