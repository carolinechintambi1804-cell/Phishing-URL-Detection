# Phishing URL Detection System

## Overview
A small Streamlit web application that checks a URL for common phishing warning signs using transparent, rule-based heuristics.

## Features
- URL input and risk score (0–100)
- Low, Medium, and High risk labels
- Explains which warning signs were found
- Checks HTTPS, IP-based hosts, `@` symbols, URL length, Punycode, subdomains, suspicious words, and selected TLDs
- Does not visit the entered website or transmit the URL

## Requirements
- Python 3.9 or newer
- Internet connection only to install Streamlit

## Run the project
1. Extract the ZIP file.
2. Open a terminal in this folder.
3. Install the dependency:
   `pip install -r requirements.txt`
4. Start the app:
   `streamlit run app.py`
5. Open the local address shown in the terminal (usually http://localhost:8501).

## Important limitation
This is an educational prototype, not a production anti-phishing service. It can produce false positives and false negatives. HTTPS does not prove that a site is trustworthy. Never enter passwords or personal data into a suspicious website.
