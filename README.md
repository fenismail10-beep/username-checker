\# Social Media Username Checker



A simple Python CLI tool to check username availability across configurable platforms using a JSON config file.



\## Features



\- Configurable platform URLs via `platforms.json`

\- Command-line interface (`argparse`) with custom timeout and delay

\- Optional JSON output export (`--output`)



\## Setup



```bash

python -m venv venv

venv\\Scripts\\Activate.ps1

pip install -r requirements.txt## Usage

python checker.py torvalds
python checker.py torvalds --output result.json

