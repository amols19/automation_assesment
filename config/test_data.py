import os


BASE_URL = "https://adnabu-store-assignment1.myshopify.com/"
PRODUCT_NAME = "The Videographer Snowboard"

# This Shopify store is password-protected. Set this before running:
# PowerShell: $env:SHOP_PASSWORD = "your_password"
STORE_PASSWORD = os.getenv("SHOP_PASSWORD", "AdNabuQA")

# Generic timeout for explicit waits.
DEFAULT_TIMEOUT_SECONDS = 20
