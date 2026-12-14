"""Download the public, logged-out calendar only. Refuse partial or inconsistent data."""

import re
from datetime import UTC, date, datetime
from html.parser import HTMLParser
from io import BytesIO
from itertools import pairwise
from pathlib import Path
from time import sleep
from urllib.request import Request, urlopen

from PIL import Image

URL = "https://github.com/users/Aftakaalovesavocado/contributions"


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.by_id = {}
        self.key = None
        self.days = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "ContributionCalendar-day" in a.get("class", "").split():
            if not all(k in a for k in ("id", "data-date", "data-level")):
                raise ValueError("Missing day attributes")
            self.by_id[a["id"]] = (a["data-date"], int(a["data-level"]))
        if tag == "tool-tip":
            self.key = a.get("for")

    def handle_data(self, data):
        s = data
        if self.key not in self.by_id:
            return
        match = re.match(r"(No|[\d,]+) contributions? on ", s.strip())
        if match:
            val = match[1].replace(",", "")
            self.days.append([*self.by_id[self.key], 0 if val == "No" else int(val)])

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.key = None


ROOT = Path(__file__).resolve().parents[1]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def validate(s):
    cal = Calendar()
    cal.feed(s)
    days = sorted(cal.days)
    heading = " ".join(re.sub(r"<[^>]*>", " ", s).split())
    total = re.search(r"([\d,]+) contributions? in the last year", heading)
    if not total or len(days) not in (365, 366, 367) or len(days) != len(cal.by_id):
        raise ValueError("Missing or partial contribution calendar")
    dates = [date.fromisoformat(d) for d, _, _ in days]
    if any((b - a).days != 1 for a, b in pairwise(dates)) or any(
        not 0 <= v <= 4 or bool(v) != bool(n) for _, v, n in days
    ):
        raise ValueError("Calendar dates or levels are inconsistent")
    if sum(n for _, _, n in days) != int(total[1].replace(",", "")):
        raise ValueError("Calendar total mismatch")
    if abs((datetime.now(UTC).date() - dates[-1]).days) > 1:
        raise ValueError("Stale calendar")
    return days[-(19 * 7 + (dates[-1].weekday() + 1) % 7 + 1) :]


def caption(rows):
    a, b = [date.fromisoformat(row[0]) for row in (rows[0], rows[-1])]
    start = f"{a.day} {MONTHS[a.month - 1]}" + (
        f" {a.year}" if a.year != b.year else ""
    )
    return f"**{sum(r[2] for r in rows)} kontribusi** · {start} – {b.day} {MONTHS[b.month - 1]} {b.year}"


def replace(raw, line):
    pattern = rb"(?m)^\*\*[0-9]+ kontribusi\*\* [^\r\n]+"
    if len(re.findall(pattern, raw)) != 1 or raw.count(b"## Contribution Mine") != 1:
        raise ValueError("Expected one Contribution Mine caption")
    return re.sub(pattern, line.encode(), raw)


def fetch():
    for delay in (0, 5, 15):
        sleep(delay)
        try:
            with urlopen(
                Request(
                    URL,
                    headers={
                        "Accept-Language": "en-US",
                        "User-Agent": "Moonclair-Profile/1.0",
                    },
                ),
                timeout=25,
            ) as res:
                return validate(res.read().decode())
        except (OSError, ValueError):
            if delay == 15:
                raise


def update(rows, root=ROOT):
    from mine import render

    md = root / "README.md"
    gif = root / "assets" / "mine.gif"
    line = caption(rows)
    new = replace(md.read_bytes(), line)
    data = render(rows)
    with Image.open(BytesIO(data)) as im:
        if (
            im.format != "GIF"
            or im.size != (960, 180)
            or im.info.get("loop") != 0
            or getattr(im, "n_frames", 0) != 88
            or len(data) > 5_000_000
        ):
            raise ValueError("Invalid animation")
        for frame in range(88):
            im.seek(frame)
            im.load()
    for path, content in ((gif, data), (md, new)):
        if path.read_bytes() != content:
            path.write_bytes(content)
    print(line, len(data), "bytes")


if __name__ == "__main__":
    update(fetch())
