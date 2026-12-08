# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/FOX0740/makefun-solana-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/FOX0740/makefun-solana-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)


A practical AI workflow formula for automating daily Solana market research and alerting. Entry for the make.fun competition: https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## Entry

```
DAILY SOLANA RESEARCH LOOP — 06:00 UTC cron.
1 INGEST: CoinGecko price/volume; Helius webhooks (top-50 transfers); Birdeye DEX volume; LunarCrush sentiment; Dune sol_daily_flows.
2 SIGNAL: flag SOL ±5%/1h, volume >2x 30d median, or whale >$1M; act on 2 of 3.
3 BRIEF: GPT-4o-mini 3-bullet summary, confidence 0-1; drop <0.6.
4 ALERT: Telegram #sol-alerts; dedupe by event hash, 4h cooldown/token; quiet 02:00-06:00 UTC except >10% moves.
5 FAIL-SAFE: retry 3x, 30s backoff; missing feed uses cached 1h snapshot, logs to Sentry; 18:00 UTC digest to Notion.
```

`main.py` writes this text to `/output/entry.txt`. The entry is 555 characters, inside the competition gate of 1–600 characters.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
