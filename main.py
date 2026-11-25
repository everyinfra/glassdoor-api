"""Glassdoor API 示例（Glassdoor API in Python）。

  python main.py search Microsoft --out companies.csv         # 搜公司 / search companies
  python main.py company "<公司链接>"                         # 公司资料 / company profile
  python main.py reviews "<公司链接>" --out reviews.csv       # 员工点评 / employee reviews
  python main.py salaries "<公司链接>" --out salaries.csv     # 薪资 / salaries
  python main.py interviews "<公司链接>" --out interviews.csv # 面试评价 / interviews
"""
import argparse

from everyinfra import fetch, report

SORTS = ["newest", "relevance", "top_rated"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按公司名搜公司 / search companies by name")
    s.add_argument("keyword")
    c = sub.add_parser("company", help="公司资料 / company profile")
    c.add_argument("url")
    r = sub.add_parser("reviews", help="员工点评 / employee reviews")
    r.add_argument("url")
    r.add_argument("--sort", choices=SORTS, help="newest / relevance / top_rated")
    sa = sub.add_parser("salaries", help="薪资 / salaries")
    sa.add_argument("url")
    i = sub.add_parser("interviews", help="面试评价 / interview reports")
    i.add_argument("url")
    for x in (s, c, r, sa, i):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "company":
        rows, charged = fetch("profile", {"url": a.url})
    elif a.cmd == "reviews":
        params = {"url": a.url, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("reviews", params)
    elif a.cmd == "salaries":
        rows, charged = fetch("salaries", {"url": a.url})
    else:
        rows, charged = fetch("interviews", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
