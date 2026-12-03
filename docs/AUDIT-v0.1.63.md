# 孙子兵法 v0.1.63 整库审校（2026-12-03）

## 一、结构
| 项 | 实测 |
|---|---|
| 母本 `book/SZ001–SZ064.md` | 64 篇，每篇 `##` 小节 14 个（合计 896），篇篇不差 |
| 单篇纯 ASCII 通道 `book/ascii/` | 64 篇，`{{`/`}}` 残留 0 |
| 合卷 `book/FULL.md` | 560,186 字节；`#` 1、`##` 64、`###` 896（篇/节两级不塌） |
| `book/index.json` | 64 条，22 字段：id/题目/pian/pian_no/zhang_no/slug/section_count/sections_index/md/md_raw/page/page_raw_html/story/story_raw_html/story_min_height/fig/fig_raw_svg/fig_width/fig_height/full_start/full_end |
| 缺链 | 0 |

## 二、图
- 故事图 `assets/story/sz001a–sz064a.html` 64 张；脏字符（`<<`／`{{`／`**`）0。
- 义理图 `assets/fig/sz001b–sz064b-*.svg` 64 张，全部 760×540。
- `docs/ch/` 64 页、`docs/fig/` 64 页，与母本一一对应。
- 页签图标：全站 `%E6%98%A5`（春）残留 0。

## 三、排版（`scripts/check_layout.py`，900px 视口，逐章）
- 64/64 章 `bad: []`（零越栏、零压字）；页面高 7,450–9,548px。

## 四、APK v0.1.63
- 2,478,878 B；`com.runze.daokedaosunzi`；versionCode 163；minSdk 21／targetSdk 35；launchable `MainActivity`（dex 内已验存在）。
- 零权限；v1+v2+v3 三签；zipalign 通过；包内 `assets/ch/` 64 页、字体 400/700 均 loaded；占位符 0。
- SHA-256 `d18f4b11c1d3e674178cd71aad8d8a5fb5171f9353db95e65daebe1c23e73770`；签名 debug 证书（非 runze-release）。
- 发布：GitHub Release `apk-v0.1.63` ＋ 站内 `docs/dl/` 镜像 ＋ 历版库 `apk/versions/`（含 MANIFEST、SHA256SUMS）。

> **2026-12-04 重签更正**：上方 debug 证书一条为重签前快照。现 APK 已换系列统一 `runze-release` 证书（SHA-256 `ab46bead…`），内容资产未变；新包 2,487,064 B，SHA-256 `9f9f3431d1e1e1ada04184c373ae1cb996d2a24d8410b68c82f6da0e1dcea464`，v1+v2+v3 三签，零权限、两字体、64 章页断链 0。
