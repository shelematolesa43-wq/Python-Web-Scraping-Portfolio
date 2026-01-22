import time
from plyer import notification
import logging
import os

# 1. Galmee (Logging) qopheessuu
if not os.path.exists("Logs"):
    os.makedirs("Logs")

logging.basicConfig(filename="Logs/price_log.txt", level=logging.INFO, format='%(asctime)s - %(message)s')

def tracker_bot(item_name, current_price, target_price):
    if current_price <= target_price:
        msg = f"Gatiin {item_name} gadi bu'eera! Amma ${current_price} qofa."
        print(msg)
        logging.info(f"SUCCESS: {msg}")
        
        # Notification erguu
        notification.notify(
            title="HIR'INA GATII!",
            message=msg,
            timeout=15
        )
    else:
        msg = f"Gatiin {item_name} ammallee ${current_price} jira. Target: ${target_price}"
        print(msg)
        logging.info(f"WAITING: {msg}")

# Hojii eegaluu
print("--- Shelema Price Tracker Bot Eegaleera ---")
item = "Laptop Dell"
target = 45000 # Gatii ati bituu barbaaddu (ETB)

# Fakkeenyaaf gatii sadii madaaluu
prices = [50000, 48000, 44500]

for p in prices:
    tracker_bot(item, p, target)
    time.sleep(3) # Sekondii 3 eegi