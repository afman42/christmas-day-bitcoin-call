"""Print a deterministic Christmas Day Bitcoin outlook using supplied facts."""

OUTLOOK = """BITCOIN: CHRISTMAS DAY 2026

Where BTC stands
On 8 December 2026, CoinGecko puts Bitcoin at about $46,567, down 1.2% in 24 hours. Its 30-day range is $43,042–$75,267: the current price is roughly 38% below the recent $75k high and much nearer the low. That is a sharp correction after a run-up, with sellers still controlling the short-term tape. The daily decline does not establish a bottom; equally, the size of the drawdown alone does not prove another collapse is coming. With Christmas only 17 days away, the path to a tradable base matters more than a sweeping long-term adoption story.

Four drivers into year-end
• Post-rally profit-taking and any leveraged-position washout can extend selling, but an eventual exhaustion of forced sellers would ease pressure without requiring fresh bullish news.
• ETF demand matters at the margin: if flows cool, fewer incremental buyers absorb supply, although no flow figures supplied here establish that cooling has occurred.
• Macro and rates expectations shape risk appetite, while year-end portfolio positioning can amplify buying or selling; tighter expected financial conditions would make a rebound harder to sustain.
• Thin holiday liquidity can exaggerate moves in either direction, and options-expiry hedging can disturb spot prices, making a brief spike less persuasive evidence of a durable recovery.

Christmas Day call
For 25 December 2026, my single price call is $48,000, with a $42,000–$54,000 range and about 55% confidence that the Christmas Day price falls inside it; this is a judgment, not a statistically calibrated probability. The central case is stabilisation as forced selling exhausts, followed by a modest bounce toward $48,000, with thin liquidity limiting conviction in sustained upside. If the roughly $43k support area breaks, the stabilisation thesis weakens and $42,000 becomes vulnerable, so the range is not a floor or ceiling.
"""


import os


def main() -> None:
    print(OUTLOOK, end="")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(OUTLOOK)


if __name__ == "__main__":
    main()
