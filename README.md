# github-trending-velocity-cli

Zero-dependency Python 3 CLI that discovers **fast-growing breakout GitHub repositories ranked by stars/day velocity** using the official GitHub Search API — works with **zero API keys** and **zero `pip install`**.

Built for developer-tools founders, VC analysts, open-source scouts, and AI/MCP agent pipelines.

---

## Quick Start

Requires Python 3.8+ (standard library only).

```bash
git clone https://github.com/toanbt09091997/github-trending-velocity-cli.git
cd github-trending-velocity-cli

# 1. Top breakout repos created in the last 14 days (sorted by stars/day)
python gh_velocity_cli.py --days 14 --limit 10

# 2. Fastest-growing Python AI/MCP repos this week
python gh_velocity_cli.py --days 7 --language python --topic ai --limit 10

# 3. Export breakout TypeScript repos to CSV
python gh_velocity_cli.py --days 30 --language typescript --min-stars 100 --format csv --out rising_ts.csv
```

*(Optional: set `GITHUB_TOKEN` env var to raise GitHub Search API rate limits.)*

---

## Want Managed Cloud Scheduling, Release Changelogs & n8n/MCP Automation?

Upgrade from ad-hoc CLI runs to automated cloud radars and browser intelligence:

- ☁️ **[GitHub Rising OSS & Releases Radar (Apify Cloud MCP Actor)](https://apify.com/toanbd_dev/github-rising-oss-releases-radar)** — Managed Apify Cloud Actor tracking breakout repos AND competitor release changelogs (ready for Claude Desktop, Cursor & n8n).
- 📦 **[n8n Finance & Compliance Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — **10 zero-API-key n8n workflows** including automated GitHub AI Radar, Hugging Face, SEC EDGAR, openFDA, EU TED, Federal Register & OSV.dev CVEs.
- ⚡ **[B2B AI & n8n Automation Kit ($19)](https://toanbui4.gumroad.com/l/cpxos)** — 5 production n8n workflows + Claude/Cursor MCP configs + Python CLI.
- 🔍 **[B2B Site X-Ray Chrome Extension ($15)](https://toanbui4.gumroad.com/l/fddzk)** — 1-click website tech stack, contacts & lead exporter (Manifest V3).
- 🌐 **[Browse All 10 Open-Source CLIs & Tools](https://toanbt09091997.github.io/)**

---

## License
MIT License — free for personal, research, and commercial use.
