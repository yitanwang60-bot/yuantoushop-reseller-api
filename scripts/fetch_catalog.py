#!/usr/bin/env python3
"""Fetch live AI subscription pricing & stock from yuantoushop.com public JSON API."""
import argparse
import json
import urllib.request

API_URL = "https://yuantoushop.com/api/public/catalog"


def main() -> None:
    parser = argparse.ArgumentParser(description="Query YuantouShop live public catalog")
    parser.add_argument("--in-stock", action="store_true", help="Only return in-stock items")
    parser.add_argument("--query", default="", help="Case-insensitive keyword filter")
    args = parser.parse_args()

    url = f"{API_URL}?inStock=1" if args.in_stock else API_URL
    req = urllib.request.Request(url, headers={"User-Agent": "yuantoushop-reseller-api/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    items = data.get("items", [])
    q = args.query.strip().lower()
    if q:
        items = [it for it in items if q in str(it.get("name", "")).lower()]

    print(f"Shop: {data.get('shop', {}).get('name', 'YuantouShop')} | Matched: {len(items)} / {data.get('totalItems')}")
    for it in items:
        print(f"#{it['id']} | CNY {it['price']:<7} | stock={it['stock']:<5} | {it['name']} -> {it.get('url', '')}")


if __name__ == "__main__":
    main()
