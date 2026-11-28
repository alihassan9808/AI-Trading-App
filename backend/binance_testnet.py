"""Testnet-only connectivity and order validation. No live trading."""
import os, time, hmac, hashlib, urllib.parse, urllib.request, json
BASE = "https://testnet.binance.vision"
def request(path, params=None, signed=False, method="GET"):
    params = dict(params or {})
    headers = {}
    if signed:
        key = os.environ["BINANCE_TESTNET_KEY"]
        secret = os.environ["BINANCE_TESTNET_SECRET"]
        params.update(timestamp=int(time.time()*1000), recvWindow=5000)
        query = urllib.parse.urlencode(params)
        params["signature"] = hmac.new(secret.encode(), query.encode(), hashlib.sha256).hexdigest()
        headers["X-MBX-APIKEY"] = key
    query = urllib.parse.urlencode(params)
    url = BASE + path
    data = None
    if method == "GET":
        if query: url += "?" + query
    else:
        data = query.encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers, method=method), timeout=10) as response:
        return json.load(response)
def quote(symbol="BTCUSDT"):
    if symbol not in ("BTCUSDT","ETHUSDT"): raise ValueError("Unsupported symbol")
    return request("/api/v3/ticker/price", {"symbol":symbol})
def account():
    return request("/api/v3/account", signed=True)
def validate_buy(symbol, amount):
    from decimal import Decimal
    amount = Decimal(str(amount))
    if symbol not in ("BTCUSDT","ETHUSDT") or not amount.is_finite() or not Decimal("10") <= amount <= Decimal("100"):
        raise ValueError("Test amount must be 10–100 USDT")
    return request("/api/v3/order/test", {"symbol":symbol,"side":"BUY","type":"MARKET","quoteOrderQty":str(amount)}, signed=True, method="POST")
if __name__ == "__main__":
    print(quote())
    if os.getenv("BINANCE_TESTNET_KEY") and os.getenv("BINANCE_TESTNET_SECRET"):
        print("Account connectivity:", isinstance(account().get("balances"), list))
        print("Order validation:", validate_buy("BTCUSDT", 10))
