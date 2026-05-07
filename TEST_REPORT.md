# Test Execution Report

## Assessment Scenario

- Scenario: Search for a product and add it to cart successfully
- URL: https://adnabu-store-assignment1.myshopify.com/
- Product: `The Videographer Snowboard`
- Automation: Python + Selenium

## Environment

- OS: Windows
- Browser: Google Chrome
- Python: (update after run)
- Selenium: (update after run)

## Execution Command

```powershell
$env:SHOP_PASSWORD="AdNabuQA"
python search_add_to_cart_single.py
```

## Result

- Status: PASS / FAIL (update after run)
- Date/Time: (update)

## Console Output

```text
Paste execution output here.
```

## Evidence

- Attach screenshots (optional but recommended):
  - Search results page showing `The Videographer Snowboard`
  - Product page
  - Cart page with product present

## Observations

- Script uses explicit waits only.
- No hardcoded sleep is used.
- Handles protected storefront password page through environment variable (`SHOP_PASSWORD`).
