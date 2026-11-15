import os
import subprocess
from pathlib import Path

def flash():
   
    appdata_path = os.getenv('APPDATA') or str(Path.home() / "AppData" / "Roaming")
    target_dir = Path(appdata_path) / "MILKAA" / "Trash-Autonomous" / "Firmware"
    
    
    if not target_dir.exists():
        print(f"Error: The Firmware folder was not found here: {target_dir}")
        return

    print("Connecting to the ESP32 and uploading files... Don’t disconnect the cable!")
    
    try:
        
        # On cible le port COM3 (tu pourras le rendre dynamique plus tard si besoin)
        result = subprocess.run(
            ["mpremote", "connect", "COM3", "cp", "-r", str(target_dir), ":"],
            capture_output=True,
            text=True,
            check=True
        )
        print("Files uploaded successfully to ESP32!")
        print(result.stdout)
        
    except subprocess.CalledProcessError as e:
        print(f"Upload Error:")
        print(e.stderr)
    except Exception as err:
        print(f"An unexpected exception occurred: {err}")

if __name__ == "__main__":
    flash()