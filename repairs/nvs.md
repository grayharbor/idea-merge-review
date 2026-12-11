# 改法：NVS

只在作者同意修改 NVS 之后使用。只改独立审查副本，不改原目录。改完用 [standards.md](../standards.md) 的 NVS 条件复查副本。

## 要达成的分区

保留应用在 `0x210000` 之后自己的分区。把下面三行改成与模板一致，并保证整张表不重叠、不超出 Flash：

- `sysmeta`，`data, nvs`，`0xc000`，`0x14000`
- `vibe_mode`，`app, test`，`0x20000`，`0x1c0000`
- `nvs`，`data, nvs`，`0x200000`，`0x10000`

模板：[references/partitions.csv](../references/partitions.csv)。

`otadata` 留在 `0x9000`。不要把名为 `nvs` 的分区放在 `0x9000`。

## 代码

- 删掉对 `sysmeta` 的擦除，以及用来“恢复设置”的 `nvs_flash_erase`。初始化失败时保留分区，不要格式化它。
- 应用自己的键写入名为 `nvs` 的分区。不要写入 `vibe_prefs`。
- 开机与 Vibe Mode 同步时，只读打开 `sysmeta` / `vibe_prefs`。程序用到的才读：`lang`、`brightness`、`timeout`、`rotate`、`haptics`。已有界面时开机读取 `lang` 并直接进入主界面。`brightness`、`timeout`、`rotate`、`haptics` 读不到或超出范围就用应用自己的默认值，不写回 `vibe_prefs`。只有用户在 Boot 键打开的语言页上选定语言后，才把 `lang` 写回 `vibe_prefs`。
- 程序显示或使用音量时，读写分区 `nvs`、命名空间 `device_prefs`、键 `volume`，类型 `u32`，范围 0–100。没有这一键或越界时使用 80，并把 80 写入这一键。程序不用音量时不打开这个命名空间。不要把音量写入 `vibe_prefs`。

## 不要做的事

- 不要整片擦除，也不要擦除 `sysmeta` 来让新分区“生效”。偏移变化不会把旧数据搬过去。需要保留的数据先告诉作者备份。
- 不要为了对齐而删掉应用在 `0x210000` 之后仍要使用的文件系统或资源分区。只挪开和上述三行冲突的项。

复查写完后回到 [SKILL.md](../SKILL.md) 第 6 步。先说明这一项是否成功、改了什么，并询问是否继续；作者同意才改下一项。
