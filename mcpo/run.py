import subprocess
import sys
import os
from dotenv import load_dotenv

load_dotenv()

subprocess.run([sys.executable, "config.py"], check=True)

subprocess.run([
    "uvx", "mcpo",
    "--port", os.getenv('PORT', '8888'),
    "--api-key", os.getenv('MCPO_API_KEY', 'top-secret'),
    "--config", "config.json",
    "--hot-reload"
])