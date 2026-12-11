# 参考资料

验收只读这个目录，不读电脑上的其他仓库。

## 会过时的部分

`partitions.csv`、`recovery-manifest.json` 和 `raylib-toolchain.json` 是从 GitHub 上 `esp-mosaico/esp-mosaico-vibe` 的 `main` 所锁定的 `esp-mosaico-utils` 提交复制来的。上游再更新后，文件夹里的副本不会自己变。

验收开始时先执行：

```sh
python scripts/refresh_references.py --check
```

输出 `status=current` 表示快照已经是 `main` 锁定的 utils。输出 `status=behind` 时先询问作者；作者同意后再执行：

```sh
python scripts/refresh_references.py
```

更新只在列出验收结果之前进行。作者拒绝或网络失败时，继续使用文件夹里的现有文件。脚本只替换分区表、固件清单、`raylib-toolchain.json` 和 `UPSTREAM.md`。

这里不保存 `vibe-mode.bin`。清单用来认识快照里的固件包版本。验收对齐的是工作区 utils 提交。技能不执行 recover，也不替换 recovery 包。

## 不跟固件版本走的部分

`language-page/` 是出厂固件第一次启动的语言选择，已去掉「之后可在设置里更改」两行，剩余元素上下居中，字号不变。`language_page.json` 与其中的 GSP 页是同一份。`factory_locale.h` 只说明 `lang` 这个键。刷新脚本不会改这些文件。
