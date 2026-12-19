#!/usr/bin/env python3
"""小説第2話を公開する。冪等。リポジトリのルートで実行する。"""
import pathlib
import shutil
import sys

root = pathlib.Path(".")
dest = root / "tsumugi/novel/ep2/index.html"
if dest.exists():
    print("ep2 already published")
    sys.exit(0)
dest.parent.mkdir(parents=True)
shutil.copy(root / "_scheduled/ep2/index.html", dest)


def patch(path, old, new):
    p = root / path
    s = p.read_text(encoding="utf-8")
    if old not in s:
        sys.exit(f"patch target not found in {path}: {old[:40]}")
    p.write_text(s.replace(old, new, 1), encoding="utf-8")


# 小説の入口：第2話カードを追加
patch(
    "tsumugi/novel/index.html",
    '  <p class="series-note">',
    '''  <article class="work-card">
    <div class="work-head">
      <span class="ep">第2話</span>
      <span class="status status-on">無料で公開中</span>
    </div>
    <h3 class="work-title">いたずらな夜風</h3>
    <p class="work-desc">雪の夜、窓を少し開けただけで書類が舞い上がる、つむぎの終業後の物語。</p>
    <div class="work-foot">
      <span></span>
      <a class="btn btn-primary btn-sm" href="ep2/">第2話を読む</a>
    </div>
  </article>

  <p class="series-note">''',
)
patch(
    "tsumugi/novel/index.html",
    "第1話「今日の仕事は、ここまで」を無料で公開中です。\">\n<meta property=\"og:title\"",
    "第1話「今日の仕事は、ここまで」、第2話「いたずらな夜風」を無料で公開中です。\">\n<meta property=\"og:title\"",
)

# 紹介サイトのトップ：小説欄とお知らせ
patch(
    "tsumugi/index.html",
    "つむぎの小説、第1話を無料で公開しています。",
    "つむぎの小説、第1話・第2話を無料で公開しています。",
)
patch(
    "tsumugi/index.html",
    '''        <a class="btn btn-primary btn-sm" href="novel/ep1/">第1話を読む</a>
      </div>
    </article>
''',
    '''        <a class="btn btn-primary btn-sm" href="novel/ep1/">第1話を読む</a>
      </div>
    </article>
    <article class="work-card">
      <div class="work-head">
        <span class="ep">第2話</span>
        <span class="status status-on">無料で公開中</span>
      </div>
      <h3 class="work-title">いたずらな夜風</h3>
      <p class="work-desc">雪の夜、窓を少し開けただけで書類が舞い上がる、つむぎの終業後の物語。</p>
      <div class="work-foot">
        <span></span>
        <a class="btn btn-primary btn-sm" href="novel/ep2/">第2話を読む</a>
      </div>
    </article>
''',
)
patch(
    "tsumugi/index.html",
    '      <li><time>2026/12/15</time>',
    '      <li><time>2026/12/25</time>小説 第2話「いたずらな夜風」を無料公開（<a href="novel/ep2/">読む</a>）</li>\n      <li><time>2026/12/15</time>',
)

# 第1話ページの末尾に第2話への案内
patch(
    "tsumugi/novel/ep1/index.html",
    '''    <p class="novel-end">（第1話 おわり）</p>''',
    '''    <p class="novel-end">（第1話 おわり）</p>
    <p class="novel-end"><a href="../ep2/">第2話「いたずらな夜風」へ</a></p>''',
)
print("published ep2")
