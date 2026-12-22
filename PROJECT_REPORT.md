# Phishing URL Detection System

## 1. Abstract
Phishing is a social-engineering attack in which an attacker attempts to trick a person into revealing sensitive information or visiting a harmful website. This project presents a simple web-based tool that examines a URL for common warning signs and assigns a heuristic risk score. The application is intended for cybersecurity education and awareness.

## 2. Problem Statement
Users may receive deceptive links through email, messages, social media, or websites. A link can look genuine while directing a user to an unsafe destination. Beginners may not know which URL characteristics deserve attention.

## 3. Objectives
- Understand common characteristics of phishing URLs.
- Build a simple tool to inspect URL text.
- Assign a risk score based on visible warning signs.
- Explain the reasons behind the result.
- Promote safe browsing habits.

## 4. Technologies Used
- Python 3
- Streamlit for the user interface
- Python standard libraries: `re`, `ipaddress`, and `urllib.parse`

## 5. Methodology
The user enters a URL. The program parses the hostname and checks a set of indicators. Examples include absence of HTTPS, use of an IP address as the hostname, an `@` symbol, excessive URL length, Punycode, many subdomains, suspicious words, and selected top-level domains. Each indicator adds points to a score, capped at 100. The score is classified as Low (0–24), Medium (25–49), or High (50–100). The application displays the findings so that the user can understand the assessment.

## 6. System Modules
1. **Input module:** accepts a URL from the user.
2. **URL parsing module:** extracts the scheme and hostname.
3. **Rule-checking module:** checks common warning signs.
4. **Scoring module:** calculates a score from 0 to 100.
5. **Result module:** displays the risk category and explanations.

## 7. Expected Output
The application displays a risk score, a risk category, and a list of findings. A URL with multiple warning signs receives a higher score than one with few detected indicators.

## 8. Testing
Test with:
- `https://www.wikipedia.org` — expected to show few common warning signs.
- `http://192.0.2.10/login/verify` — expected to flag the IP hostname, lack of HTTPS, and suspicious terms.
- `http://secure-account-login.example.top` — expected to flag lack of HTTPS, suspicious terms, and the selected TLD.

These are illustrative test inputs. A low score does not prove that a website is safe.

## 9. Advantages
- Simple interface and easy to demonstrate.
- Explains the reasons for the risk score.
- Does not open or contact the entered website.
- Helps users learn URL safety indicators.

## 10. Limitations
This project uses basic rules rather than a trained machine-learning model or live threat-intelligence database. Attackers can evade simple checks, and legitimate websites can trigger warnings. HTTPS is not proof of legitimacy. The output must not be treated as a definitive security verdict.

## 11. Future Scope
- Integrate a trusted threat-intelligence API.
- Add a larger and regularly updated domain reputation list.
- Add machine-learning classification using a properly labelled dataset.
- Provide browser-extension support.
- Store anonymized test results for analysis, with user consent.

## 12. Conclusion
The Phishing URL Detection System demonstrates how basic programming can support cybersecurity awareness. It provides an understandable first-level check of URL characteristics and encourages users to verify links before sharing personal information.
