import requests, time

def fusion_rebirth():
    print("Fusion — PoS Whale Rebirth (> 100k FSN staked in one tx)")
    seen = set()
    while True:
        r = requests.get("https://fsnex.com/api/v2/transactions?limit=40")
        for tx in r.json().get("data", []):
            h = tx["hash"]
            if h in seen: continue
            seen.add(h)

            # Fusion PoS staking contract
            if tx.get("to") != "0x00000000000000000000000000000000000000f5": continue
            if "stake" not in tx.get("input", "").lower(): continue

            amount = int(tx.get("value", "0"), 16) / 1e18
            if amount >= 100_000:  # > 100 000 FSN staked at once
                print(f"POS WHALE REBORN\n"
                      f"{amount:,.0f} FSN locked into time machine\n"
                      f"Staker: {tx['from'][:16]}...\n"
                      f"Tx: https://fsnex.com/transaction/{h}\n"
                      f"→ Fusion's time-lock staking just ate a fortune\n"
                      f"→ This whale now earns from every block forever\n"
                      f"→ Real long-term believer move\n"
                      f"{'-'*85}")
        time.sleep(2.6)

if __name__ == "__main__":
    fusion_rebirth()
