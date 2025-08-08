import os
import json
from dotenv import load_dotenv
import subprocess
# Load environment variables from .env file
load_dotenv()

config = {
    "mcpServers": {
        "n8n": {
            "type": "sse",
            "url": f"{os.environ.get('N8N_MCP_SERVER_URL')}",
            "headers": {
                "Authorization": f"Bearer {os.getenv('N8N_MCP_SERVER_TOKEN')}",
            }
        }
    }
}

if __name__ == "__main__":

        # Write the configuration to a JSON file

    with open('config.json', 'w') as config_file:
        json.dump(config, config_file, indent=2)

    