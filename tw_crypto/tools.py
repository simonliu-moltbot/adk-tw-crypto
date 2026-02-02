import requests
from typing import Dict, Any, List, Optional

def get_bitopro_ticker(pair: str = "btc_twd") -> Dict[str, Any]:
    """
    Get ticker data from BitoPro (Taiwanese Exchange).
    Args:
        pair: Trading pair, e.g., 'btc_twd', 'usdt_twd', 'eth_twd'.
    """
    url = f"https://api.bitopro.com/v3/tickers/{pair}"
    try:
        resp = requests.get(url)
        data = resp.json()
        if "data" in data:
            return data["data"]
        return {"error": "Pair not found or API error", "raw": data}
    except Exception as e:
        return {"error": str(e)}

def get_max_ticker(pair: str = "btctwd") -> Dict[str, Any]:
    """
    Get ticker data from MAX Exchange (Taiwanese Exchange).
    Args:
        pair: Trading pair, e.g., 'btctwd', 'usdttwd', 'ethtwd'.
    """
    url = "https://max-api.maicoin.com/api/v2/tickers"
    try:
        resp = requests.get(url)
        data = resp.json()
        # MAX returns all tickers in a dict keys by pair
        target = pair.lower()
        if target in data:
            return data[target]
        return {"error": f"Pair {target} not found in MAX tickers. Available keys example: btctwd, usdttwd"}
    except Exception as e:
        return {"error": str(e)}

def compare_usdt_twd() -> str:
    """
    Compare USDT/TWD price between BitoPro and MAX exchanges.
    Returns a summary string with buy/sell prices.
    """
    bito = get_bitopro_ticker("usdt_twd")
    max_ex = get_max_ticker("usdttwd")
    
    # Bito fields: lastPrice, buyPrice, sellPrice
    bito_last = bito.get("lastPrice", "N/A")
    
    # MAX fields: last, buy, sell
    max_last = max_ex.get("last", "N/A")
    
    return f"USDT/TWD Price Comparison:\nBitoPro: {bito_last} TWD\nMAX: {max_last} TWD"
