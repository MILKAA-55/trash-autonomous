import json
import os

CONFIG_FILE = "config.json"

default_config = {
    "port": "COM3",
    "baudrate": 115200,
    "timeout": 2,
    "did-upload": False
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return default_config
    
    save_config(default_config)
    return default_config

def save_config(config_data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config_data, f, indent=4)


if __name__ == "__main__":
    cfg = load_config()
    print("Configuration chargée :", cfg)