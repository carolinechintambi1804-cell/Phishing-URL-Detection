🔐 Phishing URL Detection

📌 Project Overview

Phishing URL Detection is a beginner-friendly cybersecurity project developed using Python, Flask, HTML, CSS, and JavaScript. It analyzes submitted URLs and identifies common warning signs that may indicate a phishing website.

🎯 Objectives

- Identify suspicious URLs.
- Detect common phishing indicators.
- Improve awareness of online security threats.
- Provide a simple and user-friendly interface.

✨ Features

- Simple and responsive web interface.
- URL analysis using Python Flask.
- Detects missing HTTPS.
- Identifies unusually long URLs.
- Detects IP-based hosts.
- Checks for suspicious keywords.
- Displays URL analysis results.

🛠️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript

📂 Project Structure

Phishing-URL-Detection/
│
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder

cd Phishing-URL-Detection

3. Install dependencies

pip install -r requirements.txt

4. Run the application

python app.py

5. Open in browser

Visit:

http://127.0.0.1:5000

🔍 How It Works

1. Enter a website URL in the input field.
2. Click the Analyze button.
3. The application checks the URL for common suspicious characteristics.
4. The results are displayed on the screen.

⚠️ Limitations

This project uses basic rule-based checks and does not use a trained machine-learning model or a live threat-intelligence database. Therefore, it cannot guarantee whether a website is safe or malicious.

🚀 Future Improvements

- Integrate machine-learning algorithms.
- Connect to real-time threat-intelligence databases.
- Improve phishing detection accuracy.
- Add URL reputation checking.

👩‍💻 Author

Caroline

📄 License

This project is created for educational purposes.
