from optparse import OptionParser
import time 
import random 
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


class CouponScraper:
    @staticmethod
    def get_data():
        opts = Options()
        opts.add_argument("--headless")
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)

        try:
            time.sleep(2)

            stores = ["Trendyol",   "Amazon",  "AliExpress",  "Umico",  "Kontakt Home"]
            data = []

            for store in stores:
                data.append({
                    "store": store,
                    "discount": f"{random.choice([10, 20, 50, 70])}%",
                    "code": f"PROMO{random.randint(100, 999)}",
                    "desc": f"Butun {store} mehsullarina ozel yay endirimi!",
                    "expiry":  "31.12.2026",
                    "link": "https://www.google.com/search?q=" + store + "+coupons"

                })
            return data 
        finally:
            driver.quit()

            