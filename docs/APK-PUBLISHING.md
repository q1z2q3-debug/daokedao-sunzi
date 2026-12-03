# 孙子兵法 APK 发布口径

- 包名 `com.runze.daokedaosunzi`；工程 `dist/apk-sunzi/`（不入库）。
- 构建：`cd dist/apk-sunzi && PATH=/home/user/apkbuild/jdk17/bin:$PATH bash build.sh`，产物落到 `dist/`。
- 历版库：`apk/versions/`（只增不删）＋ `MANIFEST.json` ＋ `SHA256SUMS.txt`。
- 当前版：GitHub Release `releases/tag/apk-v<版本>` 附 apk；站内再镜像一份于 `docs/dl/` 供页面直下。
- 总站：`runze-daokedao/docs/apk/<file>.apk` ＋ 重算 `SHA256SUMS.txt` ＋ `scripts/make_apk_qr.py <key>` ＋ `python3 build.py`。
- 验收五门：`aapt2 dump badging`（包名/版本/入口）、`apksigner verify`（v1/v2/v3）、`zipalign -c`、包内断链遍历为 0、字体 400/700 均 loaded、`permissions` 为空、dex 与 assets 内 `__KEY__`/`{{` 扫 0。
