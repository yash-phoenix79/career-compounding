"""Index explicit HTTP links in supplied Markdown. Output JSON to stdout."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

LINK = re.compile(r"(?:(?:\[([^\]]+)\]\()|(?<!\w))(https?://[^\s<>|)]+)")


def identity(url):
    parts = urlsplit(url)
    query = "&".join(item for item in parts.query.split("&")
                     if not item.lower().startswith("utm_"))
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(),
                       parts.path or "/", query, parts.fragment))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--search", default="", help="Match URL, label or heading")
    args = parser.parse_args()
    groups = {}
    for path in sorted(set(args.files)):
        heading = ""
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("#"):
                heading = line.strip("# *")
            for match in LINK.finditer(line):
                label, url = match.groups()
                if not label:
                    url = url.rstrip(".,;")
                key = identity(url)
                groups.setdefault(key, []).append(dict(source=str(path), line=number,
                    column=match.start(2)+1, heading=heading, label=label, original=url))
    selected = {key: rows for key, rows in sorted(groups.items())
                if any(args.search.casefold() in field.casefold()
                       for row in rows for field in (key, row["heading"], row["label"] or ""))}
    print(json.dumps(dict(raw=sum(map(len, selected.values())), unique=len(selected),
                          records=selected), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
