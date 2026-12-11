# Idea 合入验收

[English](README.md)

这是 1.1 版的 agent skill。它验收一个 ESP-Mosaico idea，并把通过后的副本整理成独立仓库。副本在自己的根目录编出 Iris 包 `build/<工程名>-system-update.irisfw`。

步骤在 [SKILL.md](SKILL.md)。通过条件在 [standards.md](standards.md)。改法在 [repairs/](repairs/)。两处不一致时以 `SKILL.md` 为准。

## 检查什么

- NVS 布局；程序使用音量时，检查 `nvs/device_prefs/volume`
- [references/UPSTREAM.md](references/UPSTREAM.md) 里记录的 Vibe Mode utils 提交
- 中英文文字，包括开机时使用已保存的语言
- Raylib 的版本锁定；不用该引擎时注明这一点
- 独立仓库形式：中英文 README、许可证、在仓库根目录编译，并且不依赖上一级 Vibe Mode 目录

检查阶段只读。你点名要改的项，agent 才改审查副本。一次改一项，报告结果后停下来等你同意再继续。编译和装到设备上是两次分开的同意。

## 目录

```text
SKILL.md              步骤
standards.md          通过条件
report-template.md    验收报告
repairs/              每一项未通过时的改法
references/           当作标准的快照
scripts/              从上游刷新快照
```

标准只来自 `references/`。agent 不拿这台电脑上其他仓库里的分区表、固件清单或语言页来当标准。

## 刷新快照

在本目录执行：

```sh
python scripts/refresh_references.py --check
```

`status=current` 表示本地快照与 `esp-mosaico/esp-mosaico-vibe` 的 `main` 所锁定的 utils 提交一致。结果是 `status=behind` 时，agent 先询问，你同意后才执行 `python scripts/refresh_references.py`。脚本只更新分区表、recovery 清单、Raylib 工具链文件和 `UPSTREAM.md`。它不下载固件 bin，也不改语言页。

## 记录

你交回 idea 的 GitHub 网址之后，agent 向 `SKILL.md` 里写明的 Notion 数据库追加一行。令牌只从环境变量 `NOTION_TOKEN` 读取。不要把令牌写进文件或对话。
