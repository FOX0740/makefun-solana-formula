"""The Daily Solana Research Formula — make.fun entry.

Writes one original daily Solana market-research workflow formula
to /output/entry.txt (the file the sealed scorer gates and the judge reads).
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH LOOP \u2014 06:00 UTC cron.\n"
    "1 INGEST: CoinGecko price/volume; Helius webhooks (top-50 transfers); "
    "Birdeye DEX volume; LunarCrush sentiment; Dune sol_daily_flows.\n"
    "2 SIGNAL: flag SOL \u00b15%/1h, volume >2x 30d median, or whale >$1M; "
    "act on 2 of 3.\n"
    "3 BRIEF: GPT-4o-mini 3-bullet summary, confidence 0-1; drop <0.6.\n"
    "4 ALERT: Telegram #sol-alerts; dedupe by event hash, 4h cooldown/token; "
    "quiet 02:00-06:00 UTC except >10% moves.\n"
    "5 FAIL-SAFE: retry 3x, 30s backoff; missing feed uses cached 1h snapshot, "
    "logs to Sentry; 18:00 UTC digest to Notion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the written file must match ENTRY exactly
    # and stay inside the competition gate of 1-600 characters.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 600, f"entry length {len(written)} outside 1-600 gate"
    assert written.strip(), "entry must not be only whitespace"
    print(ENTRY)


if __name__ == "__main__":
    main()
