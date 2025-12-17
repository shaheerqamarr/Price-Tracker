# Price Tracker

A Python script that monitors product prices and sends email alerts when prices drop below your target threshold.

## Features

- 📊 Tracks multiple product URLs from a CSV file
- 💰 Monitors prices and compares against alert thresholds
- 📧 Sends email notifications when prices drop
- 💾 Saves price history to CSV for tracking over time

## Prerequisites

- Python 3.7+
- Gmail account (for sending email alerts)
- Gmail App Password (see setup instructions below)

## Installation

1. Clone this repository or download the script

2. Install required dependencies:
```bash
pip install pandas requests beautifulsoup4 lxml price-parser python-dotenv
```

3. Create a `.env` file in the same directory as the script:
```env
EMAIL=your.email@gmail.com
EMAIL_PASSWORD=your_app_password_here
```

## Setup Gmail App Password

1. Go to your Google Account settings
2. Enable 2-Factor Authentication if not already enabled
3. Go to Security > 2-Step Verification > App passwords
4. Generate a new app password for "Mail"
5. Copy the 16-character password to your `.env` file

## Configuration

### products.csv

Create a `products.csv` file with the following columns:

```csv
product,url,alert_price
Book Title,https://books.toscrape.com/catalogue/book_123/index.html,15.00
Another Book,https://books.toscrape.com/catalogue/book_456/index.html,20.00
```

**Columns:**
- `product`: Product name for identification
- `url`: Full URL to the product page
- `alert_price`: Price threshold for alerts (you'll be notified if price drops below this)

### Script Configuration

Edit these constants at the top of the script:

```python
PRODUCT_URL_CSV = "products.csv"  # Input CSV file
PRICES_CSV = "prices.csv"          # Output CSV file for price history
SAVE_TO_CSV = True                 # Save price data to CSV
SEND_MAIL = True                   # Send email alerts
```

## Usage

Run the script:

```bash
python main.py
```

The script will:
1. Read product URLs from `products.csv`
2. Fetch current prices from each URL
3. Check if prices are below alert thresholds
4. Append results to `prices.csv` (with headers on first run)
5. Send an email if any alerts are triggered

### Automating with Cron (Linux/Mac)

To run the script daily at 9 AM:

```bash
crontab -e
```

Add this line:
```
0 9 * * * /usr/bin/python3 /path/to/price_tracker.py
```

### Automating with Task Scheduler (Windows)

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (e.g., Daily at 9:00 AM)
4. Action: Start a program
5. Program: `python.exe`
6. Arguments: `C:\path\to\main.py`

## Output

### prices.csv

The script appends tracking data:

```csv
product,url,alert_price,price,alert
Book Title,https://books.toscrape.com/...,15.00,12.99,True
Another Book,https://books.toscrape.com/...,20.00,22.50,False
```

### Email Alert

When prices drop, you'll receive an email with:
- Subject: "Price Drop Alert"
- Body: Table showing products with triggered alerts

## Troubleshooting

**Email not sending:**
- Verify your Gmail App Password is correct
- Check that 2FA is enabled on your Google account
- Ensure `.env` file is in the same directory as the script

**Price not being detected:**
- Verify the website structure hasn't changed
- Check that the CSS selector `.price_color` matches the site
- Test the URL manually in a browser

**CSV issues:**
- Ensure `products.csv` has the correct column names
- Check for proper CSV formatting (no extra spaces, valid URLs)

## Customization

### Different Website

To track prices from a different website, modify the `get_price()` function:

```python
def get_price(html):
    soup = BeautifulSoup(html, "lxml")
    el = soup.select_one("YOUR_CSS_SELECTOR")  # Change this
    price = Price.fromstring(el.text)
    return price.amount_float
```

### Email Formatting

Customize the email in the `get_mail()` function:

```python
def get_mail(df):
    subject = "Price Drop Alert"
    alerts = df[df["alert"]]
    body = f"Found {len(alerts)} price drop(s)!\n\n{alerts.to_string()}"
    return f"Subject:{subject}\n\n{body}"
```

## License

MIT License - feel free to modify and use as needed.

## Contributing

Pull requests welcome! Feel free to open issues for bugs or feature requests.
