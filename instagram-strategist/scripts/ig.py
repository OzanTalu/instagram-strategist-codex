"""Offline editorial checks for English and Turkish. Python 3.9+."""
import argparse
import csv
import json
import re
import sys
from statistics import mean, median


def words(text):
    return re.findall(r"\w+(?:['’]\w+)*", text, re.UNICODE)


def hook(text):
    tokens = words(text.lower().replace("i\u0307", "i"))
    if not tokens:
        raise ValueError("Empty opening")
    n = len(tokens)
    flags = []
    if re.match(r"^(hi everyone|hey guys|merhaba arkadaşlar|herkese merhaba)\b", " ".join(tokens)):
        flags.append("greeting")
    if re.search(r"\b(in this video|today i will|bu videoda|stop scrolling|kaydırmayı bırak)\b", text, re.I):
        flags.append("preamble")
    concrete = r"^\d|^(one|two|three|zero|iki|üç|sıfır|minute|minutes|days|dakika|gün|lira|dollars|hours|saat)$"
    stakes = r"^(lost|lose|save|saved|cost|waste|risk|mistake|failed|avoid|ruin|hata|kaybet|kazan|kurtar|kaçır|harca|boşa|pahalı)"
    address = r"^(you|your|yours|sen|sana|senin|siz|sizin|save|try|watch|deneyin|dene|bak)$"
    hits = sum(bool(re.search(concrete, t)) for t in tokens)
    risks = sum(bool(re.search(stakes, t)) for t in tokens)
    early = any(re.search(concrete, t) or re.search(stakes, t) for t in tokens[:5])
    checks = dict(length=max(0, 100-20*max(0, 5-n)-11*max(0, n-12)),
                  specificity=[15, 75, 100][min(2, hits)],
                  stakes=[20, 70, 100][min(2, risks)],
                  frontload=100 if early else 40 if flags else 65,
                  address=100 if any(re.search(address, t) for t in tokens) else 60)
    low = min(checks.values())
    score = max(0, .6*mean(checks.values()) + .4*low - 15*len(flags))
    verdict = "strong" if score >= 70 and low >= 55 and not flags else "ok" if score >= 50 else "weak"
    return dict(text=text, score=round(score, 1), verdict=verdict, checks=checks, flags=flags)


def caption(text):
    clean = re.sub(r"[\u200b\u00ad\ufeff\u2060]", "", text).strip()
    stock = re.findall(r"\b(?:game changer|unlock the power|dive into|follow for more|takipte kal|kaçırma)\b", clean, re.I)
    return dict(clean=clean, preview=clean[:125], characters=len(clean),
                hashtags=len(re.findall(r"(?<!\w)#\w+", clean)),
                review=stock, long_first_line=len(clean.split("\n")[0]) > 125)


def beats(text, wpm):
    if wpm <= 0:
        raise ValueError("Set a positive speaking rate")
    result, count = [], 0
    for line in text.splitlines():
        if line.strip():
            start = count
            count += len(words(line))
            result.append(dict(start=round(60*start/wpm, 2), end=round(60*count/wpm, 2), line=line))
    return result


def metric(row, key):
    raw = (row.get(key) or "").strip()
    if not raw:
        return None
    if not re.fullmatch(r"[0-9]+", raw):
        raise ValueError(f"Use nonnegative integer counts for {key}: {raw!r}")
    return int(raw)


def audit(stream):
    reader = csv.DictReader(stream)
    if not {"account", "post", "views"} <= set(reader.fieldnames or []):
        raise ValueError("CSV needs account,post,views")
    groups, seen, output = {}, set(), []
    for row in reader:
        account = row["account"].strip().lower().lstrip("@")
        post = (row["post"] or "").strip()
        if not account or not post or (account, post) in seen or None in row:
            raise ValueError(f"Missing, malformed or duplicate post at row {reader.line_num}")
        seen.add((account, post))
        key = (account, row.get("format") or "reel", row.get("window") or "unspecified")
        groups.setdefault(key, []).append((post, metric(row, "views"), row))
    for (account, fmt, window), items in groups.items():
        for post, views, row in items:
            others = [v for p, v, _ in items if p != post and v is not None]
            base = metric(row, "baseline")
            source = "supplied" if base is not None else f"{len(others)} peers"
            if base is None and len(others) >= 3:
                base = median(others)
            ratio = views/base if base and views is not None else None
            reach, sends = metric(row, "reach"), metric(row, "sends")
            rate = sends/reach if reach and sends is not None else None
            output.append(dict(account=account, post=post, format=fmt, window=window,
                               views=views, baseline=base, source=source,
                               multiple=round(ratio, 3) if ratio is not None else None,
                               sends_per_reach=round(rate, 6) if rate is not None else None))
    if not output:
        raise ValueError("No posts")
    return sorted(output, key=lambda r: r["multiple"] if r["multiple"] is not None else -1, reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["hook", "caption", "beats", "audit"])
    parser.add_argument("--wpm", type=int, default=145)
    args = parser.parse_args()
    text = sys.stdin.read().removeprefix("\ufeff")
    if not text.strip():
        parser.error("Provide input on stdin")
    try:
        if args.mode == "hook":
            data = sorted([hook(x) for x in text.splitlines() if x.strip()],
                          key=lambda r: r["score"], reverse=True)
        elif args.mode == "audit":
            data = audit(text.splitlines())
        elif args.mode == "beats":
            data = beats(text, args.wpm)
        else:
            data = caption(text)
    except (ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
