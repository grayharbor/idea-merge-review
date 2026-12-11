# 改法：vibe mode 版本

只在作者同意升级框架之后使用。只改独立审查副本，不改原 idea，也不改 vibe mode 仓库。改完用 [standards.md](../standards.md) 的 vibe mode 条件复查副本。

## 先读参考

读取 [references/recovery-manifest.json](../references/recovery-manifest.json) 和 [references/UPSTREAM.md](../references/UPSTREAM.md)。

升级目标是 `UPSTREAM.md` 里的 utils 提交。不要改用电脑上其他目录里的清单。`recovery-manifest.json` 只用来认识快照里的固件包版本，不拿它去更新设备。

## 仓库里怎么对齐

1. 依赖放在本仓库的组件清单或本仓库的子模块里，提交与 `UPSTREAM.md` 一致。不要在 vibe mode 仓库里 pull，也不要引用上级目录的 `submodule/`。
2. idea 若还引用已删除的 `esp-mosaico-vibe-mode` 路径，或指向上级仓库的工具路径，改到本仓库内的依赖。
3. 不要把 Vibe Mode 源码拷进 idea。

## 不更新 recover

不执行 `mosaico.py recover`。不替换 `firmware/recovery/`，不更新 `vibe-mode.bin`，不烧录、不更新设备上的 vibe mode。不要整片擦除，不要擦除 `sysmeta` 或身份、凭据分区。

作者另外要求安装 idea 时，也不要用 recover 代替安装。分区布局相同的 idea 可以装到现有设备上。

复查写完后回到 [SKILL.md](../SKILL.md) 第 6 步。先说明这一项是否成功、改了什么，并询问是否继续；作者同意才改下一项。
