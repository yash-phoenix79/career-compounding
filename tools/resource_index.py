"""Index explicit HTTP links in supplied Markdown. Output JSON to stdout."""
import argparse
import ipaddress
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

LINK = re.compile(r"(?:(?:\[([^\]]*)\]\()|(?<!\w))(https?://)", re.I)
DNS_LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", re.I)


def candidates(line):
    end = 0
    for match in LINK.finditer(line):
        start = match.start(2)
        if start < end:
            continue
        label = match.group(1)
        depth = 0
        end = match.end()
        while end < len(line):
            char = line[end]
            if char.isspace() or char in "<>|":
                break
            if char == ")":
                if depth == 0:
                    break
                depth -= 1
            elif char == "(":
                depth += 1
            end += 1
        url = line[start:end]
        if depth or (label is not None and line[end:end+1] != ")"):
            yield start, label, url, "unclosed or unsupported destination"
        else:
            yield start, label, url if label is not None else url.rstrip(".,;"), None


def identity(url):
    parts = urlsplit(url)
    host = parts.hostname
    if not host or parts.username is not None:
        raise ValueError("missing host or unsupported user information")
    if parts.netloc.startswith("["):
        if not re.fullmatch(r"\[[^\]]+\](?::[0-9]+)?", parts.netloc):
            raise ValueError("invalid bracketed host")
        ipaddress.IPv6Address(host)
    else:
        ascii_host = host.removesuffix(".").encode("idna").decode("ascii")
        if len(ascii_host) > 253 or not all(DNS_LABEL.fullmatch(label)
                                            for label in ascii_host.split(".")):
            raise ValueError("invalid hostname")
    # Accessing port validates its numeric range in urllib.
    if parts.port is None and parts.netloc.endswith(":"):
        raise ValueError("empty port")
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
    unresolved = []
    for path in sorted(set(args.files)):
        heading = ""
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("#"):
                heading = line.strip("# *")
            for start, label, url, reason in candidates(line):
                row = dict(source=str(path), line=number, column=start+1,
                           heading=heading, label=label, original=url)
                if reason is None:
                    try:
                        key = identity(url)
                    except ValueError:
                        reason = "invalid or unsupported URL authority"
                if reason:
                    unresolved.append(dict(**row, reason=reason))
                else:
                    groups.setdefault(key, []).append(row)
    selected = {key: rows for key, rows in sorted(groups.items())
                if any(args.search.casefold() in field.casefold()
                       for row in rows for field in (key, row["heading"], row["label"] or ""))}
    print(json.dumps(dict(raw=sum(map(len, selected.values())), unique=len(selected),
                          records=selected, unresolved=unresolved), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
