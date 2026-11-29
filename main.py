"""Expedia API 示例（Expedia API in Python）。

  python main.py search Tokyo --out hotels.csv          # 搜酒店 / search hotels
  python main.py hotel "<酒店链接>" --out hotel.json    # 酒店资料 / hotel detail
  python main.py reviews "<酒店链接>" --out reviews.csv # 住客评价 / reviews
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按目的地搜酒店 / search hotels")
    s.add_argument("keyword")
    h = sub.add_parser("hotel", help="酒店资料 / one hotel")
    h.add_argument("url")
    r = sub.add_parser("reviews", help="住客评价 / guest reviews")
    r.add_argument("url")
    for x in (s, h, r):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "hotel":
        rows, charged = fetch("profile", {"url": a.url})
    else:
        rows, charged = fetch("reviews", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
