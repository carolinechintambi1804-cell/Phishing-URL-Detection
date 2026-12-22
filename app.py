import re
import ipaddress
from urllib.parse import urlparse
import streamlit as st

SUSPICIOUS_WORDS = {
    "login", "verify", "update", "secure", "account", "bank",
    "password", "confirm", "free", "gift", "bonus", "urgent",
    "wallet", "payment", "signin"
}
SUSPICIOUS_TLDS = {".zip", ".mov", ".top", ".click", ".work", ".country"}

def analyze_url(raw_url):
    """Return a simple heuristic risk assessment. This is not a malware scanner."""
    url = raw_url.strip()
    if not url:
        return {"score": 0, "level": "Invalid", "findings": ["Enter a URL to analyze."]}

    candidate = url if "://" in url else "http://" + url
    parsed = urlparse(candidate)
    host = (parsed.hostname or "").lower()
    findings = []
    score = 0

    if not host or "." not in host:
        return {"score": 0, "level": "Invalid", "findings": ["The URL does not appear to contain a valid hostname."]}

    if parsed.scheme.lower() != "https":
        score += 15
        findings.append("The URL does not use HTTPS.")
    else:
        findings.append("The URL uses HTTPS (this alone does not guarantee safety).")

    if "@" in url:
        score += 20
        findings.append("The URL contains '@', which can disguise the destination.")

    try:
        ipaddress.ip_address(host)
        score += 25
        findings.append("The hostname is an IP address instead of a usual domain name.")
    except ValueError:
        pass

    if len(url) > 75:
        score += 10
        findings.append("The URL is unusually long.")
    if len(url) > 120:
        score += 5
        findings.append("The URL is very long and may hide its destination.")

    if host.startswith("xn--") or ".xn--" in host:
        score += 15
        findings.append("The domain uses Punycode, which can be used in look-alike domains.")

    labels = host.split(".")
    if len(labels) >= 5:
        score += 10
        findings.append("The domain has many subdomains.")

    matched_words = sorted(word for word in SUSPICIOUS_WORDS if word in url.lower())
    if matched_words:
        score += min(20, 5 * len(matched_words))
        findings.append("Contains suspicious terms: " + ", ".join(matched_words) + ".")

    if any(host.endswith(tld) for tld in SUSPICIOUS_TLDS):
        score += 15
        findings.append("The domain uses a TLD that deserves extra checking.")

    score = min(score, 100)
    if score >= 50:
        level = "High risk"
    elif score >= 25:
        level = "Medium risk"
    else:
        level = "Low risk"

    if len(findings) == 1:
        findings.append("No common warning signs were detected by these basic checks.")

    return {"score": score, "level": level, "findings": findings}

st.set_page_config(page_title="Phishing URL Detector", page_icon="🛡️", layout="centered")
st.title("🛡️ Phishing URL Detection System")
st.write("A beginner-friendly cybersecurity tool that checks URLs for common phishing warning signs.")
st.info("Educational prototype: results are heuristic estimates, not a guarantee that a website is safe or malicious.")

url = st.text_input("Enter a website URL", placeholder="https://example.com")
if st.button("Analyze URL", type="primary", use_container_width=True):
    result = analyze_url(url)
    if result["level"] == "Invalid":
        st.error(result["findings"][0])
    else:
        st.subheader("Analysis result")
        col1, col2 = st.columns(2)
        col1.metric("Risk score", f'{result["score"]}/100')
        col2.metric("Risk level", result["level"])
        st.progress(result["score"] / 100)
        if result["level"] == "High risk":
            st.error("Several warning signs were found. Do not enter personal information.")
        elif result["level"] == "Medium risk":
            st.warning("Check the website carefully before interacting with it.")
        else:
            st.success("Few common warning signs were detected. Still verify the website independently.")
        st.markdown("**Findings**")
        for item in result["findings"]:
            st.write("• " + item)
        st.caption("The tool does not visit the URL, download files, or submit information to the website.")

with st.expander("Try sample URLs"):
    st.code("https://www.wikipedia.org\nhttp://192.0.2.10/login/verify\nhttp://secure-account-login.example.top")
st.markdown("---")
st.caption("Cybersecurity awareness project | Use only for educational analysis of URLs.")
