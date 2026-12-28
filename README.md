⚡ Hexer-527

<p align="center">
  <b>Modular Python-Based Security Auditing Project</b>
</p><p align="center">
  <img src="https://img.shields.io/badge/Project-Hexer--527-red?style=for-the-badge">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-black?style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-Development-orange?style=for-the-badge">
</p>---

📌 About

Hexer-527 is a modular Python-based project designed for security auditing, system information, tool catalog management, dependency management, and command-line utilities.

✨ Features

- Modular Python Architecture
- Command-Line Interface
- System Information
- Browser Utilities
- Tool Catalog Management
- Dependency Management
- SHA-256 Integrity Verification
- Installation Support
- Logging and Error Handling
- Registry Management
- Automated Testing

📂 Project Structure

Hexer-527/
├── LICENSE
├── README.md
├── banner.py
├── config.py
├── main.py
├── install.sh
├── requirements.txt
├── core/
├── modules/
├── registry/
├── tools/
├── tests/
└── utils/

📱 Requirements

- Android / Linux
- Termux
- Python 3
- Git
- Internet Connection

🚀 Installation (Termux)

1. Update Packages

pkg update -y && pkg upgrade -y

2. Install Required Packages

pkg install git python coreutils -y

3. Clone Repository

git clone https://github.com/hexfade527/Hexer-527.git

4. Enter Project Directory

cd Hexer-527

5. Set Script Permissions

chmod +x install.sh

6. Install Python Dependencies

python -m pip install -r requirements.txt

7. Run Installer

./install.sh

▶️ Run Project

python main.py

🧪 Run Tests

python -m unittest discover -s tests -v

🔍 Check Python Syntax

python -m compileall -q .

🔐 SHA-256 Integrity Verification

Generate Checksums

find . -type f \
-not -path "./.git/*" \
-not -name "SHA256SUMS" \
-exec sha256sum {} \; > SHA256SUMS

Verify Files

sha256sum -c SHA256SUMS

🔄 Update Project

cd ~/Hexer-527
git pull origin main
python -m pip install -r requirements.txt

🛠️ Troubleshooting

Permission Denied:

chmod +x install.sh

Missing Python Module:

python -m pip install -r requirements.txt

Check Python Version:

python --version

Check Git Version:

git --version

⚠️ Disclaimer

This project is intended for educational purposes and authorized security auditing in controlled environments.

Only use this project on systems you own or have explicit permission to assess.

The author is not responsible for misuse.

👨‍💻 Author

Hex Fade

GitHub: https://github.com/hexfade527

Repository: https://github.com/hexfade527/Hexer-527

---

<p align="center">
  <b>HEXER-527 | BUILD • LEARN • IMPROVE</b>
</p>