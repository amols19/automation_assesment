# Python Selenium Automation Assessment

This repository contains a single interview-focused automation scenario for:

- Search a product
- Open the exact product from search results
- Add the product to cart
- Verify product is present in cart

Target store:
- https://adnabu-store-assignment1.myshopify.com/

Product used:
- `The Videographer Snowboard`

## Tech Stack

- Python 3.10+
- Selenium WebDriver
- Google Chrome

## Project Structure

- `search_add_to_cart_single.py` - standalone executable script (main submission script)
- `requirements.txt` - dependencies
- `TEST_REPORT.md` - execution/test report file

## Prerequisites

1. Install Python
2. Install Google Chrome
3. Internet access
4. Storefront password for the protected store

## Setup

```powershell
cd C:\Users\dell\Documents\python_automation_assessment
python -m pip install -r requirements.txt
```

Set store password (PowerShell):

```powershell
$env:SHOP_PASSWORD="your_store_password"
```

## Run Test Script

```powershell
python search_add_to_cart_single.py
```

Expected console output on success:

```text
PASS: 'The Videographer Snowboard' was added to cart successfully.
```

## Notes

- Script uses explicit waits (`WebDriverWait`) only.
- No hardcoded sleep is used.
- Script includes fallback for cart drawer themes by navigating to `/cart` if URL does not change automatically.

## GitHub Submission Steps

1. Create a new GitHub repository and keep it **Public**.
2. Push this project:

```powershell
cd C:\Users\dell\Documents\python_automation_assessment
git init
git add .
git commit -m "Add Python Selenium automation assessment script and docs"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```

3. Share the public repository URL in your submission.
