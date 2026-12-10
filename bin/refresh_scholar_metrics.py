#!/usr/bin/env python3
"""Refresh Google Scholar aggregate metrics into _data/scholar_metrics.yml.

Invoked by the scheduled workflow on the default branch (which checks out
al-folio-redesign). GitHub Actions IPs get HTTP 403 from Scholar, so the
job first tries direct hosts and then a read-only public proxy with retries.
Only validated, changed numbers are written -- a blocked response never
clobbers the published values.
"""
import os
import re
import sys
import time
from datetime import datetime, timezone, timedelta
from urllib.parse import quote

import requests
import yaml

UID = "arzbiNUAAAAJ"
OUT = "_data/scholar_metrics.yml"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}
DIRECT = [
    "https://scholar.google.com/citations?hl=en&user=" + UID,
    "https://scholar.google.com.hk/citations?hl=en&user=" + UID,
    "https://scholar.google.co.uk/citations?hl=en&user=" + UID,
]


def parse(html):
    vals = re.findall(r'<td class="gsc_rsb_std">([\d,]+)</td>', html)
    if len(vals) < 6:
        return None
    v = [int(x.replace(",", "")) for x in vals[:6]]
    if v[0] <= 0 or v[2] <= 0 or v[4] <= 0 or v[0] < v[1] or v[2] < v[3]:
        return None
    return {
        "citations": v[0], "citations_since": v[1],
        "h_index": v[2], "h_index_since": v[3],
        "i10_index": v[4], "i10_index_since": v[5],
    }


def fetch():
    errs = []
    for url in DIRECT:
        try:
            r = requests.get(url, headers=HEADERS, timeout=30)
            if r.status_code == 200:
                got = parse(r.text)
                if got:
                    return got
                errs.append(url.split("/")[2] + ": no metrics table")
            else:
                errs.append(url.split("/")[2] + ": HTTP " + str(r.status_code))
        except Exception as exc:
            errs.append(url.split("/")[2] + ": " + str(exc)[:80])

    # Public read-only proxy: fetches the page from its own IP, bypassing the
    # datacenter-IP block. Add a cache-busting arg so we never get a stale copy.
    for base in DIRECT[:2]:
        target = base + "&_=" + str(int(time.time()))
        proxy = "https://api.allorigins.win/raw?url=" + quote(target, safe="")
        for attempt in range(3):
            try:
                r = requests.get(proxy, headers=HEADERS, timeout=45)
                if r.status_code == 200:
                    got = parse(r.text)
                    if got:
                        return got
                    errs.append("allorigins: no metrics table")
                else:
                    errs.append("allorigins: HTTP " + str(r.status_code))
            except Exception as exc:
                errs.append("allorigins: " + str(exc)[:80])
            time.sleep(4)
    print("fetch failed: " + "; ".join(errs))
    return None


def output(name, value):
    p = os.environ.get("GITHUB_OUTPUT")
    if p:
        with open(p, "a", encoding="utf-8") as f:
            f.write(name + "=" + value + "\n")


def main():
    old = {}
    if os.path.exists(OUT):
        try:
            with open(OUT, "r", encoding="utf-8") as f:
                old = yaml.safe_load(f) or {}
        except Exception as exc:
            print("could not read existing metrics: " + str(exc))
    got = fetch()
    if not got:
        print("keeping existing metrics unchanged (best effort).")
        output("changed", "false")
        return 0
    keys = ["citations", "citations_since", "h_index", "h_index_since", "i10_index", "i10_index_since"]
    if old and all(old.get(k) == got[k] for k in keys):
        print("metrics unchanged, no commit needed: " + str(got))
        output("changed", "false")
        return 0
    tz = timezone(timedelta(hours=8))
    got["last_updated"] = datetime.now(tz).strftime("%b. %d, %Y").replace(". 0", ". ")
    got["scholar_id"] = UID
    with open(OUT, "w", encoding="utf-8") as f:
        yaml.safe_dump(got, f, allow_unicode=True, sort_keys=False)
    print("updated metrics: " + str(got))
    output("changed", "true")
    return 0


if __name__ == "__main__":
    sys.exit(main())
