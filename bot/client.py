import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

def get_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")

    client = Client(api_key, api_secret)

    client.API_URL = "https://demo.binance.com/api"
    client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"

    return client