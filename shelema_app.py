import customtkinter as ctk
from plyer import notification
import subprocess 
import os
import pandas as pd           # Dabalamuu qaba
import matplotlib.pyplot as plt # Dabalamuu qaba

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class MyApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Shelema IT Automation Tool")
        self.geometry("500x450") # Window xiqqoo bal'isneera

        self.label = ctk.CTkLabel(self, text="Python Automation Dashboard", font=("Arial", 20, "bold"))
        self.label.pack(padx=20, pady=20)

        # BUTTON 1: Web Scraper
        self.btn_scrape = ctk.CTkButton(self, text="Jechamoota Funaani", command=self.run_scraper)
        self.btn_scrape.pack(padx=20, pady=10)

        # BUTTON 2: File Manager
        self.btn_manage = ctk.CTkButton(self, text="Faayiloota Gurmeessi", command=self.run_manager)
        self.btn_manage.pack(padx=20, pady=10)

        # BUTTON 3: Analysis (Chaartii)
        self.btn_analyze = ctk.CTkButton(self, text="Ragaa Xiinxali (Graph)", command=self.run_analysis)
        self.btn_analyze.pack(padx=20, pady=10)

        self.status_label = ctk.CTkLabel(self, text="Hojiin hin eegalamne", text_color="yellow")
        self.status_label.pack(padx=20, pady=20)

    def run_scraper(self):
        self.status_label.configure(text="Web Scraping hojjechaa jira...", text_color="cyan")
        path_scraper = "c:/Users/hp/OneDrive/Desktop/phyton/Ragaalee_Barataa/web_scraper.py"
        try:
            subprocess.run(["python", path_scraper], check=True)
            self.status_label.configure(text="Milkaa'ina: Jechamootni funaanamaniiru!", text_color="green")
            notification.notify(title="Shelema App", message="Web Scraping xumurameera!")
        except Exception as e:
            self.status_label.configure(text="Dogoggora Scraper!", text_color="red")

    def run_manager(self):
        self.status_label.configure(text="Faayilootni gurmaa'aa jiru...", text_color="green")
        path_manager = "c:/Users/hp/OneDrive/Desktop/phyton/Scripts/file_manager.py"
        try:
            subprocess.run(["python", path_manager], check=True)
            self.status_label.configure(text="Milkaa'ina: Faayilootni bakka isaaniitti galaniiru!", text_color="green")
            notification.notify(title="Shelema App", message="Gurmeessi xumurameera!")
        except Exception as e:
            self.status_label.configure(text="Dogoggora Manager!", text_color="red")

    def run_analysis(self):
        self.status_label.configure(text="Xiinxalli (Analysis) hojjechaa jira...", text_color="cyan")
        # HUBADHU: Path CSV kee asitti sirreessi
        path_csv = "c:/Users/hp/OneDrive/Desktop/phyton/Data_Files/jechamoota_addunyaa.csv"
        
        try:
            if os.path.exists(path_csv):
                df = pd.read_csv(path_csv)
                counts = df['Barreessaa'].value_counts().head(10) # 10 qofa agarsiisuuf
                
                # Graph uumuu
                plt.figure(figsize=(10, 6))
                counts.plot(kind='bar', color='skyblue')
                plt.title("Barreessitoota Jechamoota Baay'ee Funaanaman")
                plt.xlabel("Barreessaa")
                plt.ylabel("Baay'ina Jechamaa")
                plt.xticks(rotation=45)
                plt.tight_layout()
                plt.show()
                
                self.status_label.configure(text="Xiinxalli (Graph) xumurameera!", text_color="green")
            else:
                self.status_label.configure(text="Error: Faayila CSV hin arganne!", text_color="red")
        except Exception as e:
            self.status_label.configure(text=f"Error: {e}", text_color="red")

if __name__ == "__main__":
    app = MyApp()
    app.mainloop()