#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建《润泽说 道可道之孙子兵法》卷首页与站首页。

源：book/*.md（前言、序、体例、篇目表）；篇文件 book/CJ###-*.md（有则并入目录）
产出：docs/book.html（封面·扉页·前言·序·体例·篇目表）、docs/index.html（目录入口）
用法：python3 scripts/build_book.py
"""
from datetime import date
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import daokedao_book as kit  # noqa: E402

SITE = "https://q1z2q3-debug.github.io/daokedao-sunzi"
REPO = "https://github.com/q1z2q3-debug/daokedao-sunzi"
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
def _build_date():
    try:
        return subprocess.check_output(['git', 'log', '-1', '--format=%cd', '--date=short'],
                                       text=True).strip() or date.today().isoformat()
    except Exception:
        return date.today().isoformat()


DATE = _build_date()


def _apk_info():
    cands = sorted(glob.glob(os.path.join(ROOT, "dist", "daokedao-sunzi-*.apk")),
                   key=lambda p: [int(x) for x in os.path.basename(p).split("-v")[1].split(".apk")[0].split(".")])
    if not cands:
        return "daokedao-sunzi.apk", "—", "—"
    p = cands[-1]
    mb = os.path.getsize(p) / 1048576.0
    import hashlib
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return os.path.basename(p), ("%.1f MB" % mb), sha[:8]


APK_NAME, APK_SIZE, APK_SHA = _apk_info()
CSS = open(os.path.join(ROOT, "scripts/_style.css"), encoding="utf-8").read()
CSS += "\n.wrap table.t{width:100%;table-layout:fixed}\n.wrap table.t td,.wrap table.t th{word-break:break-word}\n"
book = os.path.join(ROOT, "book")
docs = os.path.join(ROOT, "docs")


def md2html(path):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--no-highlight", path],
                          capture_output=True, text=True, check=True).stdout


COVER = kit.cover(
    title="孙子兵法",
    sub="孙子兵法 · 兵学通释读本",
    tag="十 三 篇 · 六 千 言",
    seal="武",
    gatha_first=("知彼知己", "百战不殆"),
    gatha_second=("不战而屈", "人之兵善"),
    meta=["底本　宋本《十一家注孙子》", "参校　《武经七书》本、银雀山汉简本",
          "体例　一篇为卷 · 章为格 · 每章十四节 · 双图双版", "v" + VER + " · 二〇二六"],
)

FRONTIS = kit.frontis(
    title="润泽说 道可道之孙子兵法",
    sub="孙子兵法 · 兵学通释读本",
    lines=[
        ("底本", "《孙子兵法》十三篇，依宋本《十一家注孙子》；曹操注为主"),
        ("参校", "《武经七书》本、银雀山汉墓竹简本（异文入校勘，不改正文）"),
        ("体例", "十三篇为卷、文意为章，共六十四章；每章十四节：章旨、原文、校勘、字义、今译、兵要、十一家、分寸、义理、时代之问、跨典、存疑、双卡、少年读"),
        ("篇次", "SZ001–SZ064，依十三篇原序连排（计四、作战四、谋攻四、形四、势四、虚实五、军争八、九变三、行军七、地形五、九地八、火攻三、用间五）"),
        ("图", "图一「故事图」单文件 HTML（战例时序），图二「义理图」手写 SVG（一句兵要压底）；一图一体，不混用"),
        ("版本", "v%s · 二〇二六" % VER),
    ],
)

SECTIONS = [("前言", "前言-读春秋之前.md"), ("序", "序-为什么读春秋.md"),
            ("体例", "体例.md"), ("篇目表", "卷表.md")]
body = []
for name, fn in SECTIONS:
    p = os.path.join(book, fn)
    if os.path.exists(p):
        body.append('<section class="ch" id="%s">%s</section>' % (name, md2html(p)))

TPL = open(os.path.join(ROOT, "scripts/_shell_book.html"), encoding="utf-8").read()
SHELL = (TPL.replace("__COVER__", COVER).replace("__FRONTIS__", FRONTIS)
            .replace("__BODY__", "\n".join(body))
            .replace("__VER__", VER).replace("__DATE__", DATE)
            .replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE))
os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, "book.html"), "w", encoding="utf-8").write(SHELL)

d = json.load(open(os.path.join(book, "chapters.json"), encoding="utf-8"))
done = sum(1 for c in d["chapters"] if glob.glob(os.path.join(book, c["id"] + "-*.md")))
total = len(d["chapters"])

groups = []
for c in d["chapters"]:
    if not glob.glob(os.path.join(book, c["id"] + "-*.md")):
        continue
    if not groups or groups[-1][0] != c["篇"]:
        groups.append((c["篇"], []))
    groups[-1][1].append(c)
grp_html = "".join(
    '<h3>%s</h3><ul class="list">%s</ul>' % (
        g, "".join('<li><a href="%s">%s　%s</a></li>'
                   % (c["page"], c["id"], c["章题"]) for c in cs))
    for g, cs in groups) or '<ul class="list"><li class="todo">正文尚未开笔。</li></ul>'

INDEX = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>润泽说 道可道之孙子兵法</title>
<style>%s</style>
</head>
<body>
<div class="bar"><div></div><div><span class="bname">润 泽 说 · 道 可 道 之 孙 子 兵 法</span></div></div>
<div class="wrap">
<h1 class="ch">润泽说 道可道之孙子兵法</h1>
<p>《孙子》十三篇不足六千言，却是中国兵学的根：它不讲怎么打，先讲要不要打、打得赢打不赢算得清不清。此本一篇为卷、文意为章，共六十四章：先看原文，再看校勘与字义，再看十一家怎么读，最后落到「分寸与边界」——哪一句可用，哪一句不可移植。</p>
<p><a href="book.html">▸ 进入卷首（封面 · 扉页 · 前言 · 序 · 体例 · 篇目表）</a></p>
<p class="t">已成 %d 章 / 共 %d 章　·　v%s</p>
<!-- apk-dl:start -->
<div class="apk-dl"><p><a class="apk-btn" href="dl/__APK__">下载安卓安装包（APK）↓　__APKSZ__</a></p>
<p class="note">零权限、断网可读，含全书全文与双图；校验值见 <a href="dl/SHA256SUMS.txt">SHA256SUMS</a>（SHA-256 __APKSHA__…）。</p></div>
<!-- apk-dl:end -->
<h2>已成章目</h2>
%s
<div class="foot"><div>润泽说 道可道之孙子兵法　v%s　（%s）</div>
<div><a href="book.html">卷首</a><a href="%s">GitHub</a></div></div>
</div>
</body>
</html>
""" % (CSS, done, total, VER, grp_html, VER, DATE, REPO)

INDEX = (INDEX.replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE)
         .replace("__APKSHA__", APK_SHA))
open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(INDEX)
open(os.path.join(docs, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
print("book.html / index.html 已出，已成 %d/%d 章" % (done, total))
