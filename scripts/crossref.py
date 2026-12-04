"""Search public Crossref records or look up one DOI. Writes JSON to stdout."""

import argparse
import json
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlencode
from urllib.request import Request, urlopen


# DOI normalization and publication year adapted from K-Dense Inc. (MIT).
# See THIRD-PARTY-NOTICES.md for the source revision and license.
def normalize_doi(value):
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", value.strip(), flags=re.I)
    return unquote(value).lower()


def publication_year(record):
    for field in ("published-print", "published-online", "published", "issued"):
        dates = (record.get(field) or {}).get("date-parts") or []
        if dates and dates[0]:
            return dates[0][0]
    return None


def metadata(record):
    authors = []
    for author in record.get("author", []):
        name = " ".join(filter(None, (author.get("given"), author.get("family"))))
        if name or author.get("name"):
            authors.append(name or author["name"])
    doi = record["DOI"]
    return {
        "title": next(iter(record.get("title") or []), ""),
        "authors": authors,
        "year": publication_year(record),
        "publication": next(iter(record.get("container-title") or []), ""),
        "publisher": record.get("publisher"),
        "type": record.get("type"),
        "doi": doi,
        "url": "https://doi.org/" + quote(doi, safe="/"),
    }


def crossref_message(endpoint):
    request = Request(
        "https://api.crossref.org/works" + endpoint,
        headers={"User-Agent": "research-next-step/1.0", "Accept": "application/json"},
    )
    try:
        response = urlopen(request, timeout=20)
    except HTTPError as error:
        if error.code not in (429, 503):
            raise
        delay = (error.headers or {}).get("Retry-After", "2").strip()
        # Honor longer or date-based cooldowns by switching sources for this turn.
        if not delay.isascii() or not delay.isdigit() or int(delay) > 5:
            raise
        error.close()
        time.sleep(int(delay))
        response = urlopen(request, timeout=20)
    with response:
        payload = json.load(response)
    if payload.get("status") != "ok" or not isinstance(payload.get("message"), dict):
        raise ValueError("Crossref 返回了无法识别的内容。")
    return payload["message"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    search = modes.add_parser("search", help="按公开主题词或书目信息查找候选题录")
    search.add_argument("query")
    search.add_argument("--limit", type=int, choices=range(1, 11), default=5, metavar="1..10")
    lookup = modes.add_parser("doi", help="按 DOI 或 doi.org 链接查登记题录")
    lookup.add_argument("identifier")
    args = parser.parse_args()
    if args.mode == "doi":
        doi = normalize_doi(args.identifier)
        if not re.fullmatch(r"10\.\d{4,9}/\S+", doi):
            parser.error("请提供完整的 DOI 或 doi.org 链接。")
    elif not args.query.strip():
        parser.error("请提供公开主题词或题名。")

    try:
        if args.mode == "search":
            params = urlencode({"query.bibliographic": args.query, "rows": args.limit})
            records = crossref_message("?" + params)["items"]
            result = [metadata(record) for record in records if record.get("DOI")]
        else:
            record = crossref_message("/" + quote(doi, safe=""))
            if record.get("DOI", "").lower() != doi:
                raise ValueError("返回的 DOI 与请求不同，请核对出版社页面。")
            result = metadata(record)
    except HTTPError as error:
        if error.code == 404 and args.mode == "doi":
            parser.exit(1, "Crossref 未找到这条题录，可继续查 doi.org 或出版社。\n")
        if error.code in (429, 503):
            parser.exit(1, f"Crossref 暂时繁忙（HTTP {error.code}），本轮可转查期刊、出版社或馆藏目录。\n")
        parser.exit(1, f"Crossref 本次查询未完成（HTTP {error.code}）。\n")
    except (URLError, OSError, ValueError, KeyError) as error:
        parser.exit(1, f"本次未能读取 Crossref 题录：{error}\n")

    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
