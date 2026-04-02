# PRICE TRACKER (Python automation project)

## Description

This project is a python-based automation tool that tracks product prices from an e-commerce website and sends email alerts when price changes.
It is designed to simulate a real-world use case where businesses monitor competitor prices automatically.


## Features 

1. Scrapes product data from multiple URLs 
2. Tracks price changes over time
3. Sends email alerts when the price drops
4. Stores previous prices in .txt files
5. Automatically creates data/ folder for storage
6. Can be scheduled to run automatically using Task Scheduler


## How it works

1. The script fetches product pages using requests
2. Extracts product title and price using BeautifulSoup
3. Saves price data into individual .txt files
4. Compares current price with previous price
5. Sends an email alert if the price drops
6. Updates stored price for future runs


## Installation

```bash
git clone <Your-repo-link>
cd PriceTracker
pip install requests beautifulsoup4
```


## How to run

1. Open scripts.py
2. Replace Email credentials
    ```
    sender = "YOUR_@gmail.com"
    password = "YOUR_APP_PASSWORD"
    receiver = "YOUR_@gmail.com"
    ```
3. Run the script
    python scripts.py


## Automation (optional)

You can automate this script using Windows Task Scheduler to run:
  Daily
  Hourly
  Or at custom intervals
This allows continuous price monitoring without manual executions.


## Project Structure

```
PriceTracker/ 
├── scripts.py 
├── data/ 
│  ├── product1.txt 
│  ├── product2.txt 
├── README.md
```


## Example Output

```
Title: Walt Disney's Alice in Wonderland
Price: 12.96
Price dropped!
------------------------------
```


## Important Notes

1. Do not upload your real email password to GitHub
2. Use a Gmail App Password instead
3. This project is for educational and practice purposes


## Skills Demonstrated

1. Python Scripting 
2. Web scraping
3. File handling 
4. Automation logic
5. Email Integration (SMTP)
6. Task Scheduling


## Future Improvements

1. Track more products dynamically
2. Store data in CSV or database
3. Add a web dashboard
4. Send alerts via Telegram or WhatsApp


## Author

This project was built as a part of my learning journey to practice python automation and real-world problem solving.


## Example Output

Here is a screenshot of the script running:

![Price Tracker Output](screenshots/example_output.png)
