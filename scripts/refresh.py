#!/usr/bin/env python3
"""Refresh FiR.in's live data. Runs in GitHub Actions (stdlib only).

- data/news.json    : headlines from Google News RSS queries, tagged law / cyber
- data/videos.json  : latest uploads from YouTube channels (channel RSS)
- data/links.json   : weekly reachability check of state police portal links
- sitemap.xml       : lastmod bumped for the live pages

Every source fails soft: if a fetch fails, the previous data is kept.
"""
import datetime as dt
import email.utils
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
UA = "Mozilla/5.0 (compatible; FiR.in-refresh/1.0; +https://fir.in/)"
NOW = dt.datetime.now(dt.timezone.utc)

NEWS_QUERIES = [
    ("law", '"Zero FIR"'),
    ("law", '"e-FIR" police'),
    ("law", "BNSS FIR registration"),
    ("law", "FIR Supreme Court police registration"),
    ("law", "new criminal laws BNS BNSS police"),
    ("law", "police complaint online portal citizen"),
    ("cyber", "cyber fraud 1930 helpline"),
    ("cyber", '"digital arrest" scam'),
    ("cyber", "cybercrime.gov.in complaint fraud"),
    ("cyber", "UPI fraud police alert"),
]
BLOCK = re.compile(r"\b(rape|minor girl|gangrape|murdered|beheaded|suicide)\b", re.I)
# Keep the feed on-topic and politically neutral.
RELEVANT = re.compile(r"\bFIRs?\b|e-FIR|zero FIR|BNSS|\bBNS\b|new criminal law|complaint|cyber|fraud|scam|1930|helpline|portal|digital arrest|police station|legal aid", re.I)
POLITICAL = re.compile(r"\b(BJP|Congress|AAP|TMC|DMK|AIADMK|Shiv Sena|NCP|RJD|JD\(U\)|Samajwadi|BSP|Modi|Gandhi|Kejriwal|Mamata|Adityanath|Owaisi|Thackeray|Pawar|election|elections|poll|polls|MLA|MLAs|MLC|ATR|citizenship)\b", re.I)


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-IN,en;q=0.9",
                                               "Cookie": "CONSENT=YES+1; SOCS=CAI"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def load(name, default):
    try:
        with open(os.path.join(DATA, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def save(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def iso(d):
    return d.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def news():
    items, seen = [], set()
    for tag, q in NEWS_QUERIES:
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q + " when:30d", "hl": "en-IN", "gl": "IN", "ceid": "IN:en"})
        try:
            root = ET.fromstring(fetch(url))
        except Exception as e:  # noqa: BLE001
            print("news fail", q, e, file=sys.stderr)
            continue
        for it in root.iter("item"):
            title = html.unescape((it.findtext("title") or "").strip())
            link = (it.findtext("link") or "").strip()
            src = (it.findtext("source") or "").strip()
            pub = it.findtext("pubDate")
            if not title or not link:
                continue
            if src and title.endswith(" - " + src):
                title = title[: -(len(src) + 3)]
            if BLOCK.search(title) or POLITICAL.search(title) or not RELEVANT.search(title):
                continue
            key = re.sub(r"\W+", "", title.lower())[:80]
            if key in seen:
                continue
            seen.add(key)
            try:
                d = email.utils.parsedate_to_datetime(pub)
            except Exception:
                d = NOW
            items.append({"t": title, "u": link, "s": src, "d": iso(d), "tag": tag})
    items.sort(key=lambda x: x["d"], reverse=True)
    return items[:90]


def resolve_channel(handle):
    try:
        page = fetch("https://www.youtube.com/@" + handle).decode("utf-8", "ignore")
    except Exception as e:  # noqa: BLE001
        print("yt resolve fail", handle, e, file=sys.stderr)
        return None
    for pat in (r'"externalId":"(UC[\w-]{22})"', r'<meta itemprop="identifier" content="(UC[\w-]{22})"', r'"channelId":"(UC[\w-]{22})"'):
        m = re.search(pat, page)
        if m:
            return m.group(1)
    return None


VIDEO_QUERIES = ["how to file FIR online", "zero FIR explained", "e-FIR kaise kare", "police FIR not registered remedy",
                 "cyber fraud 1930 helpline", "digital arrest scam awareness", "BNSS new criminal laws explained", "rights of arrested person India"]
TRUSTED = re.compile(r"police|livelaw|bar ?& ?bench|bar and bench|nyaaya|cyber ?dost|i4c|\bpib\b|dd news|sansad|nalsa|legal|law|judiciary|advocate|vakil|kanoon", re.I)


def _walk(o, key):
    if isinstance(o, dict):
        if key in o:
            yield o[key]
        for v in o.values():
            yield from _walk(v, key)
    elif isinstance(o, list):
        for v in o:
            yield from _walk(v, key)


def _ago(txt):
    m = re.search(r"(\d+)\s+(minute|hour|day|week|month|year)", txt or "")
    if not m:
        return NOW
    n, u = int(m.group(1)), m.group(2)
    days = {"minute": 1 / 1440, "hour": 1 / 24, "day": 1, "week": 7, "month": 30, "year": 365}[u] * n
    return NOW - dt.timedelta(days=days)


def search_videos(per_query=4):
    found = []
    for q in VIDEO_QUERIES:
        try:
            page = fetch("https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": q, "sp": "EgIQAQ=="})).decode("utf-8", "ignore")
            m = re.search(r"var ytInitialData = (\{.*?\});</script>", page) or re.search(r'window\["ytInitialData"\] = (\{.*?\});', page)
            if not m:
                continue
            j = json.loads(m.group(1))
        except Exception as e:  # noqa: BLE001
            print("yt search fail", q, e, file=sys.stderr)
            continue
        n = 0
        for vr in _walk(j, "videoRenderer"):
            vid = vr.get("videoId")
            title = "".join(r.get("text", "") for r in vr.get("title", {}).get("runs", []))
            owner = "".join(r.get("text", "") for r in vr.get("ownerText", {}).get("runs", []))
            if not vid or not title or not TRUSTED.search(owner) or BLOCK.search(title):
                continue
            when = _ago(vr.get("publishedTimeText", {}).get("simpleText", ""))
            found.append({"id": vid, "t": title, "ch": owner, "d": iso(when), "q": q})
            n += 1
            if n >= per_query:
                break
    return found


def videos(prev_items):
    chans = load("channels.json", {"channels": []})
    changed = False
    out = []
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    for c in chans["channels"]:
        if not c.get("id") and c.get("handle") and not c.get("unresolvable"):
            cid = resolve_channel(c["handle"])
            if cid:
                c["id"] = cid
            else:
                c["unresolvable"] = True
            changed = True
        if not c.get("id"):
            continue
        try:
            root = ET.fromstring(fetch("https://www.youtube.com/feeds/videos.xml?channel_id=" + c["id"]))
        except Exception as e:  # noqa: BLE001
            print("yt feed fail", c.get("name"), e, file=sys.stderr)
            out.extend([v for v in prev_items if v.get("ch") == c.get("name")])
            continue
        n = 0
        for e in root.findall("a:entry", ns):
            vid = e.findtext("yt:videoId", namespaces=ns)
            title = (e.findtext("a:title", namespaces=ns) or "").strip()
            pub = e.findtext("a:published", namespaces=ns) or iso(NOW)
            if not vid or not title or BLOCK.search(title):
                continue
            out.append({"id": vid, "t": title, "ch": c.get("name", ""), "d": pub[:19] + "Z"})
            n += 1
            if n >= c.get("max", 6):
                break
    if changed:
        save("channels.json", chans)
    seen = {v["id"] for v in out}
    for v in search_videos():
        if v["id"] not in seen:
            seen.add(v["id"])
            out.append(v)
    out.sort(key=lambda v: v["d"], reverse=True)
    return out[:48] if out else prev_items


def link_check(force=False):
    prev = load("links.json", {"checked": None, "ok": {}})
    if not force and prev.get("checked"):
        try:
            last = dt.datetime.fromisoformat(prev["checked"].replace("Z", "+00:00"))
            if (NOW - last).days < 7:
                return None
        except Exception:
            pass
    sys.path.insert(0, os.path.join(ROOT, "src"))
    from data import STATES  # noqa: E402
    urls = sorted({u for s in STATES for u in (s["site"], s["portal"]) if u})
    from concurrent.futures import ThreadPoolExecutor

    def check(u):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=12) as r:
                return u, 200 <= r.status < 400
        except Exception as e:  # noqa: BLE001
            print("link", u, e, file=sys.stderr)
            return u, False

    with ThreadPoolExecutor(max_workers=12) as ex:
        ok = dict(ex.map(check, urls))
    return {"checked": iso(NOW), "ok": ok}


def touch_sitemap():
    p = os.path.join(ROOT, "sitemap.xml")
    try:
        s = open(p, encoding="utf-8").read()
    except FileNotFoundError:
        return
    day = NOW.strftime("%Y-%m-%d")
    for path in ("states/",):
        s = re.sub(r"(<loc>[^<]*/" + re.escape(path) + r"</loc><lastmod>)[^<]+", r"\g<1>" + day, s)
    s = re.sub(r"(<loc>https://fir\.in/</loc><lastmod>)[^<]+", r"\g<1>" + day, s)
    open(p, "w", encoding="utf-8").write(s)


def main():
    os.makedirs(DATA, exist_ok=True)
    prev_n = load("news.json", {"items": []})
    items = news()
    if items:
        save("news.json", {"updated": iso(NOW), "items": items})
    prev_v = load("videos.json", {"items": []})
    v = videos(prev_v.get("items", []))
    save("videos.json", {"updated": iso(NOW) if v else prev_v.get("updated"), "items": v})
    lk = link_check(force="--links" in sys.argv)
    if lk:
        save("links.json", lk)
    touch_sitemap()
    print("news", len(items or prev_n.get("items", [])), "videos", len(v), "links", "checked" if lk else "skipped")


if __name__ == "__main__":
    main()
