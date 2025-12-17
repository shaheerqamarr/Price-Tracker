import smtplib
import pandas as pd
import requests
from bs4 import BeautifulSoup
from price_parser import Price
import os
from dotenv import load_dotenv
import ssl

load_dotenv()
PRODUCT_URL_CSV = "products.csv"
SAVE_TO_CSV = True
PRICES_CSV = "prices.csv"
SEND_MAIL = True

def get_urls(csv_file):
    df = pd.read_csv(csv_file)
    return df

def process_products(df):
    updated_products = []
    for product in df.to_dict("records"):
        html = get_response(product["url"])
        product["price"] = get_price(html)
        product["alert"] = product["price"] < product["alert_price"]
        updated_products.append(product)
    return pd.DataFrame(updated_products)

def get_response(url):
    response = requests.get(url)
    return response.text

def get_price(html):
    soup = BeautifulSoup(html, "lxml")
    el = soup.select_one(".price_color")
    price = Price.fromstring(el.text)
    return price.amount_float

def get_mail(df):
    subject = "Price Drop Alert!"
    alerts = df[df["alert"]]
    
    body = f"Great news! {len(alerts)} product(s) dropped below your alert price:\n\n"
    body += "=" * 60 + "\n\n"
    
    for _, row in alerts.iterrows():
        body += f"Product: {row['product']}\n"
        body += f"   Current Price: ${row['price']:.2f}\n"
        body += f"   Alert Price: ${row['alert_price']:.2f}\n"
        body += f"   Savings: ${row['alert_price'] - row['price']:.2f}\n"
        body += f"   Link: {row['url']}\n\n"
    
    body += "=" * 60 + "\n"
    body += "Happy shopping!"
    
    return f"Subject:{subject}\n\n{body}"

def send_mail(df):
    alerts = df[df["alert"]]
    if alerts.empty:
        print("No price alerts to send")
        return

    message_text = get_mail(df)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context()) as smtp:
        smtp.login(os.getenv("EMAIL"), os.getenv("EMAIL_PASSWORD"))
        smtp.sendmail(os.getenv("EMAIL"), os.getenv("EMAIL"), message_text)

def main():
    df = get_urls(PRODUCT_URL_CSV)
    df_updated = process_products(df)
    if SAVE_TO_CSV:
        file_exists = os.path.exists(PRICES_CSV)
        df_updated.to_csv(PRICES_CSV, index=False, mode="a", header=not file_exists)
    if SEND_MAIL:
        send_mail(df_updated)

if __name__ == "__main__":
    main()