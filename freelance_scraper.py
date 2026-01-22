import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_professional(urls):
    all_data = []
    
    # Header kun akka weebsaayitiin sun "Bot" ta'uu kee hin beekne gargaara
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    for url in urls:
        print(f"Ragaa funaanaa jira: {url}")
        try:
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Fakeenyaaf mataduree fi gatii (Bakka kana akka weebsaayitichaatti jijjiirra)
            # Ammaaf meeshaa 'Quotes' sana irratti haa yaallu
            items = soup.find_all('div', class_='quote')
            
            for item in items:
                data = {
                    "Text": item.find('span', class_='text').text,
                    "Author": item.find('small', class_='author').text,
                    "Source": url
                }
                all_data.append(data)
            
            time.sleep(2) # Weebsaayitii akka hin nuffisiisneef (Anti-block)
            
        except Exception as e:
            print(f"Dogoggora uumame {url}: {e}")

    # Gara Excel/CSV jijjiiruu
    df = pd.DataFrame(all_data)
    df.to_csv("fiverr_order_result.csv", index=False)
    print("Milkaa'ina! Faayilli 'fiverr_order_result.csv' qophaa'eera.")

# Fakkeenyaaf URL baay'ee
target_links = [
    "http://quotes.toscrape.com/page/1/",
    "http://quotes.toscrape.com/page/2/"
]

scrape_professional(target_links)