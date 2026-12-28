⚡ HEXER-527

A modular Python-based security auditing console for Android Termux and Linux. HEXER-527 organizes its functionality into separate core components, feature modules, utilities, and registry systems through a structured command-line interface.

The project is designed to provide an organized environment for system information, dependency management, tool catalog management, registry operations, and security-auditing utilities.

Legal & Ethical Use

HEXER-527 is intended for educational purposes and authorized security auditing.

Only use this project on systems, networks, or accounts you own or have explicit authorization to test. Users are responsible for complying with applicable laws and obtaining permission before conducting security assessments.

Core Components

Category| Components
Core Architecture| Architecture, Bootstrap, Logger
Dependency Management| Dependency Manager, Installer
Registry Management| Registry, Categories
File Verification| SHA-256 Verifier
System Information| System Information, Architecture Detection
Browser Utilities| Browser Module
Search & History| Search, History
Utilities| Colors, Checker, Helpers, Menu
Testing| Architecture, Installer, Registry

The project separates its functionality into independent modules. Core components handle shared operations, while modules and utilities provide additional functionality.

Installation

# Update Termux
pkg update -y && pkg upgrade -y

# Install required packages
pkg install git python coreutils -y

# Clone repository
git clone https://github.com/hexfade527/Hexer-527.git

# Enter project directory
cd Hexer-527

# Set executable permission
chmod +x install.sh

# Install Python dependencies
python -m pip install -r requirements.txt

# Run installer
./install.sh

The installation process prepares the project environment and runs its installer script. Python dependencies are managed through "requirements.txt".

The installer should be reviewed before execution. Installation results depend on your operating system, available packages, architecture, and network connectivity.

Running

python main.py

The application starts through its main Python entry point.

The project includes separate modules for system information, browser utilities, search, history, and category management.

Testing

Run the project's unit tests:

python -m unittest discover -s tests -v

Check Python syntax:

python -m compileall -q .

Platform Compatibility

Primary Platform: Android Termux.

Other Target Environments:

- ARMv7 / ARMhf
- ARM64 / AArch64
- Debian Linux
- Kali Linux

Actual compatibility depends on Python version, system architecture, available dependencies, and individual component support.

Platform Notes

Termux and conventional Linux distributions have different package-management environments.

- Termux uses "pkg" for package management.
- Debian and Kali Linux use "apt".
- Python dependencies are installed through "pip".
- Some external utilities may require platform-specific installation.
- ARM-based devices may have different binary availability.

Check your Python version:

python --version

Check system architecture:

uname -m

Project Structure

Hexer-527/
├── LICENSE
├── README.md
├── banner.py
├── config.py
├── main.py
├── install.sh
├── requirements.txt
│
├── core/
│   ├── __init__.py
│   ├── architecture.py
│   ├── bootstrap.py
│   ├── dependency_manager.py
│   ├── downloader.py
│   ├── installer.py
│   ├── logger.py
│   ├── registry.py
│   └── verifier.py
│
├── modules/
│   ├── __init__.py
│   ├── browser.py
│   ├── categories.py
│   ├── history.py
│   ├── search.py
│   └── system_info.py
│
├── registry/
│   ├── categories.json
│   └── tools.json
│
├── tools/
│   ├── build_registry.py
│   └── catalog.py
│
├── tests/
│   ├── test_architecture.py
│   ├── test_installer.py
│   └── test_registry.py
│
└── utils/
    ├── __init__.py
    ├── checker.py
    ├── colors.py
    ├── helpers.py
    └── menu.py

Design Notes

- Modular Architecture: Components are separated according to their responsibilities.
- Centralized Configuration: Project configuration is maintained in "config.py".
- Dependency Management: Dedicated components handle dependency-related operations.
- Architecture Detection: The project includes architecture-related detection functionality.
- Registry System: JSON registry files organize categories and tool metadata.
- Integrity Verification: The verifier component supports file verification.
- Logging: A dedicated logger component handles application logging.
- Testing: Unit tests cover architecture, installer, and registry components.

File Integrity Verification

Generate a SHA-256 checksum manifest:

find . -type f -not -path "./.git/*" -not -name "SHA256SUMS" -exec sha256sum {} \; > SHA256SUMS

Verify the files:

sha256sum -c SHA256SUMS

Updating

Pull the latest changes:

cd ~/Hexer-527
git pull origin main

Update Python dependencies:

python -m pip install -r requirements.txt

Troubleshooting

Permission Denied

chmod +x install.sh

Missing Python Dependencies

python -m pip install -r requirements.txt

Check Git Installation

git --version

Check Python Installation

python --version

Disclaimer

This project is intended for educational purposes and authorized security auditing.

Only use the software on systems you own or have explicit permission to assess.

The developer is not responsible for unauthorized or unlawful use.

Author

HEX FADE

GitHub: "@hexfade527" (https://github.com/hexfade527)

Repository: "HEXER-527" (https://github.com/hexfade527/Hexer-527)

---

<p align="center">
  <b>HEXER-527</b>
  <br>
  BUILD • LEARN • AUDIT • IMPROVE
</p>