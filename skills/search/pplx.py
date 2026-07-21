#!/usr/bin/env python3
"""Query the Perplexity Agent API (https://api.perplexity.ai/v1/agent).

Requires PERPLEXITY_API_KEY in the environment.
Prints the answer text followed by a numbered source list.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

API_URL = "https://api.perplexity.ai/v1/agent"


def extract_text(resp):
    if resp.get("output_text"):
        return resp["output_text"]
    parts = []
    for item in resp.get("output", []):
        if item.get("type") == "message":
            for part in item.get("content", []):
                if part.get("type") == "output_text":
                    parts.append(part.get("text", ""))
    return "\n".join(parts)


def extract_sources(resp):
    seen = {}
    for item in resp.get("output", []):
        if item.get("type") == "search_results":
            for res in item.get("results", []):
                url = res.get("url")
                if url and url not in seen:
                    seen[url] = (res.get("id"), res.get("title", ""))
    return [(rid, title, url) for url, (rid, title) in seen.items()]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("query", help="the question or research task")
    p.add_argument(
        "--preset",
        default="low",
        choices=["fast", "low", "medium", "high", "xhigh"],
        help="fast=quick lookup, low=balanced (default), medium=reasoning, "
        "high=deep research (slow, minutes), xhigh=adds code sandbox",
    )
    p.add_argument("--recency", choices=["day", "week", "month", "year"])
    p.add_argument("--domains", help="comma-separated domain filter, e.g. sec.gov,reuters.com")
    p.add_argument("--instructions", help="system-prompt style guidance")
    p.add_argument("--json", action="store_true", help="dump the raw response JSON")
    a = p.parse_args()

    key = os.environ.get("PERPLEXITY_API_KEY")
    if not key:
        sys.exit("error: PERPLEXITY_API_KEY not set")

    body = {"preset": a.preset, "input": a.query}
    if a.instructions:
        body["instructions"] = a.instructions
    filters = {}
    if a.recency:
        filters["search_recency_filter"] = a.recency
    if a.domains:
        filters["search_domain_filter"] = a.domains.split(",")
    if filters:
        body["tools"] = [{"type": "web_search", "filters": filters}]

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=590) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode(errors='replace')[:2000]}")

    if a.json:
        json.dump(resp, sys.stdout, indent=2)
        return

    print(extract_text(resp))
    sources = extract_sources(resp)
    if sources:
        print("\nSources:")
        for rid, title, url in sources:
            print(f"[{rid}] {title} — {url}")


if __name__ == "__main__":
    main()
