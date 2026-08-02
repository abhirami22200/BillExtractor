import requests
import os

headers = {
    "Authorization":f"Zoho-oauthtoken {os.getenv('ZOHO_ACCESS_TOKEN')}"
}

payload = {

    "date":"2026-08-01",

    "amount":580,

    "description":"ABC Medical Receipt"
}

requests.post(

    f"https://www.zohoapis.in/books/v3/expenses?organization_id={os.getenv('ZOHO_ORGANIZATION_ID')}",

    json=payload,

    headers=headers

)