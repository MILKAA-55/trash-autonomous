import customtkinter as ctk
from download import Download
from flash import flash
from pathlib import Path
from config import load_config, save_config
import urllib.request
import os
import zipfile
import shutil
import serial.tools.list_ports

ctk.set_appearance_mode("dark")



class DashboardApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Trash-Autonomous | Dashboard by MILKAA ")
        self.geometry("920x750")
        self.minsize(480, 400)
        self.grid_columnconfigure(0, weight=1)
        self.config = load_config()

        appdata_path = os.getenv('APPDATA') or str(Path.home() / "AppData" / "Roaming")
        self.target_dir = Path(appdata_path) / "MILKAA" / "Trash-Autonomous" / "Firmware"

        self.title_label = ctk.CTkLabel(
            self,
            text="Trash-Autonomous Dashboard",
            justify="center",
            font=("Open Sans", 35, "bold"),
        )
        self.title_label.grid(row=1, column=0, pady=20, sticky="ew")
        print("Hi there! Thx for using Trash-Autonomous. I advice to you of comeback regular to install the last version of the firmware of 'Trash-Autonomous'. ")

        self.status = ctk.CTkLabel(
            self,
            text="Connect your PC to the ESP32 port.",
            font=("Open Sans", 18),
            wraplength=620,
        )
        self.status.grid(row=2, column=0, pady=10)

        self.port_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.port_frame.grid(row=3, column=0, pady=10)

        ports_list = self.get_serial_ports()
        self.ports_combo = ctk.CTkComboBox(
            self.port_frame,
            values=ports_list if ports_list else ["No ports detected..."],
            border_color="green",
            width=300,
            font=("Open Sans", 12),
            state="readonly",
        )
        self.ports_combo.pack(side="left", padx=5)
        if ports_list:
            self.ports_combo.set(ports_list[0])

        self.refresh_btn = ctk.CTkButton(
            self.port_frame,
            text="Refresh",
            command=self.refresh_ports,
            fg_color="green",
            width=100,
            cursor="hand2",
        )
        self.refresh_btn.pack(side="left", padx=5)

        self.buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.buttons_frame.grid(row=4, column=0, pady=10)

        self.blank_btn = ctk.CTkButton(
            self.buttons_frame,
            text="Make blank Trash-Autonomous",
            fg_color="Red",
            cursor="hand2",
            hover_color="#e41e1e",
            command=self.blank,  
        )
        self.blank_btn.grid(row=0, column=1, padx=8)

        self.btn = ctk.CTkButton(
            self.buttons_frame,
            text="Upload the code",
            fg_color="Orange",
            cursor="hand2",
            hover_color="#ebc040",
            command=self.download,
        )
        self.btn.grid(row=0, column=0, padx=8)

        self.v = ctk.CTkLabel(self, text="Version: 1.1 | By MILKAA")
        self.v.grid(row=5, column=0, pady=15, sticky="ew")


        self.go_btn = ctk.CTkButton(
            self,
            text="Go to Dashboard",
            command=self.save_it,
            fg_color="pink",
            width=100,
            cursor="hand2",
        )
        self.go_btn.grid(row=11)
    
    def root(self):
        print("Root")
        for widget in self.winfo_children():
            widget.destroy()
            title = ctk.CTkLabel(self, text="Hi")
            title.grid(row=1)

    def save_it(self):
        self.config["did-upload"] = True
        save_config(self.config)
        self.root()

    def get_serial_ports(self):
        ports = serial.tools.list_ports.comports()
        return [port.device for port in ports]

    def refresh_ports(self):
        ports_list = self.get_serial_ports()
        if ports_list:
            self.ports_combo.configure(values=ports_list)
            self.ports_combo.set(ports_list[0])
        else:
            self.ports_combo.configure(values=["No ports detected..."])
            self.ports_combo.set("No ports detected...")

    def blank(self):
        print("Ahh")
        if self.target_dir.exists():
            shutil.rmtree(self.target_dir)
            print("Existing folder 'Firmware' successfully deleted.")
            self.status.configure(text="Existing folder 'Firmware' successfully deleted.")
        else:
            self.status.configure(text="The file did not already exist.")
            
        self.target_dir.mkdir(parents=True, exist_ok=True)

    def download(self):
        print("start!")
        selected_port = self.ports_combo.get()

        if not selected_port or selected_port == "No ports detected...":
            self.status.configure(text="Error: Pls select a port before upload, we must know where push the firmware.")
            print("Error: select a port.")
            return 

        downloader = Download()
        self.status.configure(text=downloader.message)
        self.after(3000, self.download_it)

    def download_it(self):
        print("Gonna download the folder 'firmware'.")
        self.status.configure(text="Téléchargement du firmware en cours...")

        url = "https://github.com/MILKAA-55/trash-autonomous/archive/5c91b4caf6ea98017a2554d23d733e9420e78996.zip"
        
        if self.target_dir.exists():
            shutil.rmtree(self.target_dir)

        self.target_dir.mkdir(parents=True, exist_ok=True)
        
        appdata_path = os.getenv('APPDATA') or str(Path.home() / "AppData" / "Roaming")
        zip_path = Path(appdata_path) / "MILKAA" / "Trash-Autonomous" / "temp_firmware.zip"

        try: 
            self.status.configure(text="Download the folder from GitHub...")
            urllib.request.urlretrieve(url, zip_path)
            
            self.status.configure(text="Extraction des fichiers...")
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                for member in zip_ref.namelist():
                    if "Firmware/" in member and not member.endswith("Firmware/"):
                        relative_path = member.split("Firmware/", 1)[1]
                        if relative_path:
                            target_file_path = self.target_dir / relative_path
                            if member.endswith('/'):
                                target_file_path.mkdir(parents=True, exist_ok=True)
                            else:
                                target_file_path.parent.mkdir(parents=True, exist_ok=True)
                                with zip_ref.open(member) as source, open(target_file_path, "wb") as target:
                                    target.write(source.read())
        except Exception as e:
            print(f"Download Error: {e}")
            self.status.configure(text=f"Error: {e}")
            
        if zip_path.exists():
            zip_path.unlink()

        self.status.configure(text=f"Files saved successfully in: {self.target_dir}")
        print(f"Firmware downloaded and extracted in {self.target_dir}")
        self.status.configure(text="Flash firmware to the ESP32! Yeah. Read the cmd.")
        flash()




def write():
    print("Write in?")


if __name__ == "__main__":
    app = DashboardApp()
    app.mainloop()