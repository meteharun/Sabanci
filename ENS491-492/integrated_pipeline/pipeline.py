import time

from mail_utils import get_emails, send_email
from temp import main

EMAIL_ADDRESS = "supteamforyou@gmail.com"
PASSWORD = "baxsaaoqqidykhvf"

if __name__ == "__main__":
    print("Starting pipeline...")
    while True:
        try:
            emails = get_emails(user=EMAIL_ADDRESS, password=PASSWORD, only_unread=True)
            
            for html, sender, company in emails:
                
                subject = main(inputHTML=html, outputHTML=html.replace("index", "output"))             
                time.sleep(5)   # Google image downloader bazen thread kapatmiyo, tek çözüm az beklemek!


        except Exception as e:
            print(e)
            print("\n=================\n*****************\nDue to Error will sleep for 10 seconds!\n*****************\n=================\n")
            time.sleep(10)
