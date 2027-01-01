#!/usr/bin/env python3
"""小説第3話を公開する。冪等。リポジトリのルートで実行する。"""
import pathlib
import shutil
import sys

root = pathlib.Path(".")
dest = root / "tsumugi/novel/ep3/index.html"
if dest.exists():
    print("ep3 already published")
    sys.exit(0)

DESC = "書類の束からのぞく金の星。差出人のない封筒が、つむぎを忘れていた約束へ導く物語。"
edits = {}


def patch(path, old, new):
    s = edits.get(path) or (root / path).read_text(encoding="utf-8")
    if s.count(old) != 1:
        sys.exit(f"patch target not found exactly once in {path}: {old[:40]}")
    edits[path] = s.replace(old, new)


def card(indent, href):
    lines = [
        '<article class="work-card">',
        '  <div class="work-head">',
        '    <span class="ep">第3話</span>',
        '    <span class="status status-on">無料で公開中</span>',
        "  </div>",
        '  <h3 class="work-title">星が導く忘れもの</h3>',
        f'  <p class="work-desc">{DESC}</p>',
        '  <div class="work-foot">',
        "    <span></span>",
        f'    <a class="btn btn-primary btn-sm" href="{href}">第3話を読む</a>',
        "  </div>",
        "</article>",
    ]
    return "".join(f"{indent}{line}\n" for line in lines)


# 小説の入口：第3話カードと説明文
patch("tsumugi/novel/index.html", '  <p class="series-note">', card("  ", "ep3/") + '\n  <p class="series-note">')
patch(
    "tsumugi/novel/index.html",
    "第2話「いたずらな夜風」を無料で公開中です。",
    "第2話「いたずらな夜風」、第3話「星が導く忘れもの」を無料で公開中です。",
)

# 紹介サイトのトップ：小説欄とお知らせ
top = "tsumugi/index.html"
patch(top, "つむぎの小説、第1話・第2話を無料で公開しています。", "つむぎの小説、第1話〜第3話を無料で公開しています。")
ep2 = """        <a class="btn btn-primary btn-sm" href="novel/ep2/">第2話を読む</a>
      </div>
    </article>
"""
patch(top, ep2, ep2 + card("    ", "novel/ep3/"))
news = "      <li><time>2026/12/25</time>"
patch(top, news, '      <li><time>2027/01/25</time>小説 第3話「星が導く忘れもの」を無料公開（<a href="novel/ep3/">読む</a>）</li>\n' + news)

# 第2話ページの末尾に第3話への案内
end = '    <p class="novel-end">（第2話 おわり）</p>'
patch("tsumugi/novel/ep2/index.html", end, end + '\n    <p class="novel-end"><a href="../ep3/">第3話「星が導く忘れもの」へ</a></p>')

# すべての置換が成功してから書き込む
for path, s in edits.items():
    (root / path).write_text(s, encoding="utf-8")
dest.parent.mkdir(parents=True)
shutil.copy(root / "_scheduled/ep3/index.html", dest)
print("published ep3")
