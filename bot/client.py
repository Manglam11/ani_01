import os
import time
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

BASE_URL = "https://testnet.binancefuture.com/fapi"

def get_client():
    if not API_KEY or not API_SECRET:
        raise ValueError("Keys are not found!")

    client = Client(API_KEY, API_SECRET)

    # Futures testnet endpoint
    client.FUTURES_URL = BASE_URL

    # TIME SYNC FIX (works in all versions)
    server_time = client.get_server_time()
    client.timestamp_offset = server_time["serverTime"] - int(time.time() * 1000)

    return client
