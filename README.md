# 润泽说 道可道之孙子兵法

《孙子》十三篇通释读本。十三篇为卷，文意为章，共六十四章；每章十四节：章旨、原文、校勘、字义与句读、今译、兵要、十一家、分寸与边界、义理、时代之问、跨典、存疑、双卡、少年读。

底本用宋本《十一家注孙子》，参校《武经七书》本与银雀山汉简本；异文入校勘与存疑，不改正文。

> 站点：https://q1z2q3-debug.github.io/daokedao-sunzi/
> 卷首：https://q1z2q3-debug.github.io/daokedao-sunzi/book.html
> 首章：https://q1z2q3-debug.github.io/daokedao-sunzi/ch/sz001.html

## 体例要点

- **一图一体**：故事图用 HTML（战例时序），义理图用手写 SVG（一句兵要压底，760×540）；不混用、不每图出双版。
- **诡道有界**：第八节「分寸与边界」每章先写「不可」，再写「可」；「诡道」只限战场对敌，不可移植于客户、同伴、契约、公共信息。
- **少年读只讲知与备**：原文涉「诡」「诈」「诱」处，必加界定「这是对敌人的，不是对朋友的」。
- **异说不折中**：作者、篇次、文字三系之争并列，标明本书取何说、为何取。

## 给大模型／脚本读

- 合卷：`book/FULL.md`（章为 `## SZxxx`、节为 `### `）
- 索引：`book/index.json`（逐章 `full_start/full_end`、逐节 `sections_index[].start/end`，均为 UTF-8 字节偏移；`page/story/fig` 走 Pages，`*_raw_*` 走 GitHub raw）
- 单章源文：`book/ascii/SZ001.md … SZ064.md`（纯 ASCII 文件名，图以链接给出，无模板占位）
- 路由说明：`docs/llms.txt`

## 构建

```bash
python3 scripts/build_book.py      # 卷首与目录
python3 scripts/build_site.py      # 章页 + sitemap（末尾自动跑守门）
python3 scripts/build_ascii.py     # 单章清洗（图占位 → raw 直链）
python3 scripts/build_llm_bundle.py# 合卷 + 索引 + llms.txt
```

## 许可

正文与图：CC BY-NC-SA 4.0；经文属公有领域；构建代码：MIT（见 `LICENSE-CODE`）。商业使用与第三方素材边界见 `NOTICE.md`。

## 引用

润泽. 润泽说 道可道之孙子兵法：v0.1.0. 2026. https://q1z2q3-debug.github.io/daokedao-sunzi/
