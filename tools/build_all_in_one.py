"""mirai-gikai/ の9つをつないで、mirai-gikai/all-in-one.md を作る。

  python tools/build_all_in_one.py           作る（中身が同じなら、作った日も変えない）
  python tools/build_all_in_one.py --check   9つと食い違っていないかを見る（違えば終了コード1。何も書かない）

9つのどれかを直したら、作り直す。all-in-one.md は手で直さない。
"""

import datetime
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
DIR = pathlib.Path(__file__).resolve().parent.parent / "mirai-gikai"
OUT = DIR / "all-in-one.md"
REPO = "https://github.com/tomato-hida/kyozai"
FILES = [
    "README.md",
    "01-data-flow.md",
    "02-placement.md",
    "03-setup-steps.md",
    "04-checks.md",
    "05-roles.md",
    "06-first-session.md",
    "07-box-ai.md",
    "08-after-publish.md",
]
DATE = re.compile(r"作った日：\d{4}-\d{2}-\d{2}")


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def plain_link(m):
    """ファイルどうしのリンクを字だけにする。外の URL へのリンクは、そのまま残す。"""
    text, target = m.group(1), m.group(2)
    if re.match(r"https?://", target):
        return m.group(0)
    if not target.strip():
        return m.group(0)  # 「[ ]( )」という形の説明。リンクではない
    if target == "../README.md":
        return f"{text}（{REPO}）"
    name = target.split("#")[0]
    if name not in FILES:
        sys.exit(f"止めました：つなぐ9つに無いファイルへのリンクがあります：{target}")
    return name if text in name else f"{text}（{name}）"


def build(date):
    actual = {p.name for p in DIR.glob("*.md")} - {OUT.name}
    if actual != set(FILES):
        sys.exit(f"止めました：FILES と mirai-gikai/ の中身が違います：{sorted(actual ^ set(FILES))}")
    n = len(FILES)
    parts = [
        "# みらい議会の作り方（とまと版）：1つにまとめたファイル\n\n"
        f"これは{n}つをつないだ写しです。もとは {REPO} 。作った日：{date}\n\n"
        f"- URL を開けない AI のためのものです。ここに{n}つの全部が入っているので、{n}つの URL を開く必要はありません。\n"
        "- 本文に出てくるファイル名（`01-data-flow.md` など）は、下の「【2/9】01-data-flow.md」のような見出しの所を指します。\n"
        "- テンプレートの指示書と、高山版のファイルは、ここに入っていません。要るのに開けないときは、開けないと人に伝えて、貼ってもらってください。\n"
        "- 利用の条件は CC BY 4.0 です。作った人：とまと\n"
    ]
    for i, name in enumerate(FILES, 1):
        body = re.sub(r"\[([^\]]*)\]\(([^)]+)\)", plain_link, read(DIR / name)).strip()
        parts.append(f"---\n\n# 【{i}/{n}】{name}\n\n{body}\n")
    return "\n".join(parts)


def main():
    args = sys.argv[1:]
    if args not in ([], ["--check"]):
        sys.exit(__doc__)
    old = read(OUT) if OUT.exists() else ""
    m = DATE.search(old)
    same = bool(m) and build(m.group(0).split("：")[1]) == old
    if args:
        print("9つと同じです" if same else "9つと食い違っています。python tools/build_all_in_one.py で作り直してください")
        sys.exit(0 if same else 1)
    if same:
        print("9つと同じなので、書きませんでした")
        return
    text = build(datetime.date.today().isoformat())
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"作りました：{OUT.name} {len(text):,}字")


main()
