#!/usr/bin/env python3
"""Submit dannygong.com sitemap URLs to IndexNow.

Run only after a production deploy approved by Danny.
Use --dry-run to print the request without contacting any server.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
HOST = "dannygong.com"
ENDPOINT = "https://api.indexnow.org/indexnow"
USER_AGENT = "dannygong-indexnow/1.0"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as response:
        return response.status, response.headers, response.read()


def build_payload():
    sources = [
        p for p in (ROOT / "scripts" / "src").glob("*.txt")
        if re.fullmatch(r"[0-9a-f]{32}", p.stem)
    ]
    if len(sources) != 1:
        raise ValueError("Expected exactly one IndexNow key file in scripts/src/")
    key = sources[0].read_text(encoding="utf-8")
    if key != sources[0].stem:
        raise ValueError("The IndexNow key file must contain only its filename key")

    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    urls = []
    for node in sitemap.findall("s:url/s:loc", ns):
        url = (node.text or "").strip()
        parsed = urlsplit(url)
        if parsed.scheme != "https" or parsed.netloc != HOST:
            raise ValueError(f"Sitemap URL is not on https://{HOST}: {url}")
        if url not in urls:
            urls.append(url)
    if not urls:
        raise ValueError("The sitemap contains no URLs")
    if len(urls) > 10000:
        raise ValueError("IndexNow accepts at most 10,000 URLs per request")
    return {
        "host": HOST,
        "key": key,
        "keyLocation": f"https://{HOST}/{key}.txt",
        "urlList": urls,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="print the payload without sending any request")
    args = parser.parse_args()
    try:
        payload = build_payload()
        if args.dry_run:
            print(json.dumps(payload, indent=2))
            return 0

        # Do not submit until the production site serves this key.
        status, headers, body = fetch(payload["keyLocation"])
        content_type = headers.get("Content-Type", "").split(";")[0].strip().lower()
        if status != 200 or body != payload["key"].encode("utf-8") or content_type != "text/plain":
            raise ValueError("The production site does not serve the expected IndexNow key file. Nothing was submitted.")

        _, _, live_sitemap = fetch(f"https://{HOST}/sitemap.xml")
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        live_urls = {
            (node.text or "").strip()
            for node in ET.fromstring(live_sitemap).findall("s:url/s:loc", ns)
        }
        if live_urls != set(payload["urlList"]):
            raise ValueError("The local and production sitemaps list different URLs. Nothing was submitted.")

        req = urllib.request.Request(
            ENDPOINT,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json; charset=utf-8",
                "User-Agent": USER_AGENT,
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=30) as response:
            status = response.status
        if status not in (200, 202):
            raise ValueError(f"IndexNow returned HTTP {status}")
        print(f"IndexNow accepted {len(payload['urlList'])} URLs (HTTP {status}).")
        return 0
    except urllib.error.HTTPError as exc:
        print(f"Error: {exc.url} returned HTTP {exc.code}.", file=sys.stderr)
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
