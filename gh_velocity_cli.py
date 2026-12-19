#!/usr/bin/env python3
"""
github-trending-velocity-cli — Zero-dependency Python CLI ranking breakout GitHub repositories
by stars/day velocity using the official GitHub Search API.
Works with zero API keys (optionally reads GITHUB_TOKEN env var for 5,000 req/hr).
"""

import argparse
import csv
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

SEARCH_URL = "https://api.github.com/search/repositories"


def fetch_velocity_repos(days: int = 14, language: str = "", topic: str = "", min_stars: int = 50, limit: int = 10):
    now = datetime.datetime.now(datetime.timezone.utc)
    since = (now - datetime.timedelta(days=max(1, days))).strftime("%Y-%m-%d")

    q_parts = [f"created:>={since}", f"stars:>={max(1, min_stars)}"]
    if language:
        q_parts.append(f"language:{language.strip()}")
    if topic:
        q_parts.append(f"topic:{topic.strip()}")

    params = {
        "q": " ".join(q_parts),
        "sort": "stars",
        "order": "desc",
        "per_page": str(max(1, min(limit * 2, 50))),
    }
    url = f"{SEARCH_URL}?{urllib.parse.urlencode(params)}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "github-trending-velocity-cli/1.0 (+https://github.com/toanbt09091997/github-trending-velocity-cli)",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API HTTP {e.code}: {body[:250]}") from e

    rows = []
    for item in data.get("items", []):
        created_str = item.get("created_at", "")
        try:
            created_dt = datetime.datetime.strptime(created_str, "%Y-%m-%dT%H:%M:%SZ").replace(
                tzinfo=datetime.timezone.utc
            )
            age_days = max(0.5, (now - created_dt).total_seconds() / 86400.0)
        except Exception:
            age_days = float(days)
        stars = int(item.get("stargazers_count", 0))
        velocity = round(stars / age_days, 1)
        rows.append(
            {
                "full_name": item.get("full_name", ""),
                "stars": stars,
                "age_days": round(age_days, 1),
                "stars_per_day": velocity,
                "language": item.get("language") or "Unknown",
                "forks": int(item.get("forks_count", 0)),
                "topics": ", ".join((item.get("topics") or [])[:5]),
                "description": (item.get("description") or "").replace("\n", " ")[:160],
                "url": item.get("html_url", ""),
            }
        )

    rows.sort(key=lambda r: r["stars_per_day"], reverse=True)
    return rows[: max(1, min(limit, 50))]


def main():
    parser = argparse.ArgumentParser(
        description="Zero-dependency GitHub breakout repository velocity radar (ranked by stars/day)."
    )
    parser.add_argument("--days", type=int, default=14, help="Lookback window in days (default: 14)")
    parser.add_argument("--language", default="", help="Optional language filter (e.g. python, typescript, rust)")
    parser.add_argument("--topic", default="", help="Optional topic filter (e.g. mcp, ai, agent)")
    parser.add_argument("--min-stars", type=int, default=50, help="Minimum star count (default: 50)")
    parser.add_argument("--limit", type=int, default=10, help="Max repos to display (1-50, default: 10)")
    parser.add_argument("--format", choices=["table", "json", "csv"], default="table", help="Output format")
    parser.add_argument("--out", default="", help="Optional output file path")
    args = parser.parse_args()

    rows = fetch_velocity_repos(args.days, args.language, args.topic, args.min_stars, args.limit)

    if args.format == "json":
        output = json.dumps({"days": args.days, "count": len(rows), "repos": rows}, indent=2, ensure_ascii=False)
    elif args.format == "csv":
        if not rows:
            output = ""
        else:
            from io import StringIO

            buf = StringIO()
            writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
            output = buf.getvalue()
    else:
        if not rows:
            output = "No matching breakout repositories found."
        else:
            lines = [f"TOP {len(rows)} BREAKOUT GITHUB REPOS (last {args.days} days, sorted by stars/day):"]
            for i, r in enumerate(rows, 1):
                lines.append(
                    f"{i}. {r['full_name']} [{r['language']}] | ★{r['stars']} ({r['stars_per_day']}/day, {r['age_days']}d) | {r['url']}"
                )
                if r["description"]:
                    lines.append(f"   {r['description'][:120]}")
            output = "\n".join(lines)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as fp:
            fp.write(output)
        print(f"Saved {len(rows)} repositories to {args.out}")
    else:
        print(output)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
