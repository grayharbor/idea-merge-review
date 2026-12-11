---
name: idea-merge-review
description: >-
  验收 ESP-Mosaico idea，并整理成可独立编译的正式仓库，版本 1.1。
  检查 NVS、中英文、游戏引擎和仓库形式。作者同意后才改独立审查副本，不放进 vibe mode 仓库。
  开机只同步程序用到的 Vibe Mode 参数。程序使用音量时，读写 nvs/device_prefs/volume。
  独立仓库在自己的根目录编出 system-update.irisfw。每改完一项先说明结果，作者同意才继续。
  编译和装机分开同意。用户提到 idea 合入、验收、review、独立仓库或 1.1 时使用。
---

# Idea 合入验收 1.1

按下面的顺序引导作者。检查阶段不复制、不改文件、不构建。作者没有点名要改之前，停在验收报告。

对照资料只在本 skill 的 [references/](references/README.md)。不要读取电脑上其他仓库里的分区表、固件清单或语言页来当标准。通过条件与 [standards.md](standards.md) 一致，改法与 `repairs/` 一致；两边冲突时以本文件为准。报告格式见 [report-template.md](report-template.md)。

检查和修改阶段不写 Notion。作者交回 GitHub 网址之后，按第 8 步把名称和网址追加到指定数据库。

## 1. 询问要验收的 idea

先问作者要 review 哪个 idea 仓库，请对方给出工程目录的路径。

对方这条消息里已经给出明确目录时，复述该路径，然后进入第 2 步。没有路径时停在这里，不要把当前打开的目录、桌面上别的工程或工作区里的 `projects/` 猜成目标。

记下这个路径。后面的检查只读它。它称为「原目录」，在作者同意修改之前不要改它。

## 2. 核对参考资料是不是上游当前快照

在本 skill 根目录执行：

```sh
python scripts/refresh_references.py --check
```

这条命令只对比 GitHub 上 `esp-mosaico/esp-mosaico-vibe` 的 `main` 所锁定的 utils，大约几秒，不下载 bin，不改 idea。

- `status=current`：告诉作者参考资料已是当前快照，进入第 3 步。
- `status=behind`：列出本地的 `local_version`、`local_utils` 和远程的 `remote_version`、`remote_utils`。询问是否更新 skill 里的分区表、固件清单和 `raylib-toolchain.json`。同意后执行 `python scripts/refresh_references.py`，确认输出 `status=updated`，再用新快照进入第 3 步。拒绝则声明本次沿用现有快照，进入第 3 步。
- 网络失败：说明失败原因，声明沿用现有快照，不要猜测上游版本。

语言页 `references/language_page.json` 和 `references/factory_locale.h` 不在这次更新里。

更新必须发生在列出验收结果之前。报告已经给出之后，不要再运行刷新，否则同一次验收的通过条件会变。

## 3. 只读检查

读 [references/UPSTREAM.md](references/UPSTREAM.md)、[references/recovery-manifest.json](references/recovery-manifest.json)、[references/partitions.csv](references/partitions.csv) 和 [references/raylib-toolchain.json](references/raylib-toolchain.json)。只搜索原目录里的源码，跳过 `build`、`build-*`、`managed_components` 和 `.codex-runs`。

### 分类

始终输出，不算失败。每条都要有依据文件。证据不足写「未判定」，不要为了分类改代码。

拓展子板：

- 无：没有子板槽、EEPROM 板类型或扩展 I2C。
- 有：写明左槽、右槽或未区分槽，以及具体类型。
- 教育套件对照 `EDU_MOD_*`：按键、触摸、舵机、RGB 矩阵、编码器、N20、红外、灯环。
- 标准子板对照 `mosaico_board_type_t`：手柄、平衡车、显示、相机、传感器、IO 扩展、TOF、矩阵灯、热成像、继电器、按键灯、交互。
- 源码出现 NFC 时单独写，不并进上面的类型。

类型按主要行为选一个：工具实用、游戏娱乐、教育套件、通信互联、产测或演示。

### NVS

读原目录的 `partitions.csv`。下面三行的名字、类型、偏移和大小必须同时一致，否则未通过：

- `sysmeta`：`data, nvs`，`0xc000`，`0x14000`
- `vibe_mode`：`app, test`，`0x20000`，`0x1c0000`
- `nvs`：`data, nvs`，`0x200000`，`0x10000`

名为 `nvs` 的分区落在 `0x9000` 也未通过。`0x210000` 之后的应用分区可以不同，不因此失败。`otadata` 应留在 `0x9000`。

代码里出现 `nvs_flash_erase`，或 `nvs_flash_erase_partition` 的目标是 `sysmeta`，未通过。应用把自己的键写入 `vibe_prefs`，未通过。

开机可以只读 `sysmeta` / `vibe_prefs` 里程序真正用到的参数。可同步的键是 `lang`、`brightness`、`timeout`、`rotate`、`haptics`。用到的才读。没有用到的键被读取或改写，未通过。已有界面时，语言算用到的参数。读不到或超出范围时用工程自己的默认值，不写回 `vibe_prefs`，这不算失败。

程序显示或使用音量，却没有读写分区 `nvs`、命名空间 `device_prefs`、键 `volume`，未通过。这个键是 `u32`，范围 0–100；没有键或越界时默认 80，并写回 80。程序不用音量时去读写 `volume`，也未通过。不要到 `vibe_prefs` 里找音量。

### vibe mode 版本

目标是 `UPSTREAM.md` 里的 utils 提交。不要到 skill 以外再找一份「更新的」清单。看本仓库声明的依赖提交或版本，不要看它是不是放在某个 vibe mode 目录里。

依赖写在本仓库里，并且提交或版本与快照一致，即通过。依赖指向上级 vibe 仓库、`../../submodule/`，或已删除的 `esp-mosaico-vibe-mode` 路径，未通过。必须放进 vibe mode 仓库才能编译，也未通过。

`firmware/recovery/`、`vibe-mode.bin` 和设备上正在运行的固件不作为通过条件。不因此要求更新 recovery 包，也不执行 `mosaico.py recover`。

### 独立仓库

对照 [standards.md](standards.md) 的「独立仓库」。副本必须能单独克隆，并在自己的根目录编出 `build/<工程名>-system-update.irisfw`。缺 `README.md`、`README_CN.md`、`LICENSE`、`mosaico-tools` 或 ESP-Iris 打包工具，编译命令依赖上级 vibe mode 目录，或源码里写了本机绝对路径，未通过。改法是 [repairs/standalone.md](repairs/standalone.md)。

### 游戏引擎

没有 Raylib 依赖时，写入已通过，说明「不使用该引擎」。

有依赖时必须同时满足：`idf_component.yml` 中为 `espressif2022/raylib-lite-engine`，版本等于 `raylib-toolchain.json` 的 `version` 并写成 `==` 精确版本，且没有 `override_path`。`RAYLIB_LITE_ENGINE_ROOT`、源文件、头文件或 Board 路径都不指向 `submodule/raylib-lite-engine`。

Registry 仍是这个 Raylib 组件，只是不再把引擎源码放进 vibe 仓库当子模块。指向旧子模块、版本不是精确版本、或 `components/gen_bmgr_codes` 仍引用旧子模块，都未通过。

### 中英文

用户能在设备上看到的文字要有中文和英文，并由 `sysmeta` / `vibe_prefs` / `lang` 选择：1 是英文，2 是简体中文。日志、协议字段和调试串口不算。开局语言页上的 `English` 和 `简体中文` 保持原文。

先做 standards.md 里的可见内容清点，再判断。清点表写进报告。不要只打开看起来像封面的几张图。

通过要同时满足三件：`lang` 能保存；文字框里的字能画出来；画在图里的字有对应的英文图。只满足语言键不算通过。清点表里每条可见文字都有中文和英文，并且运行时按 `sysmeta` / `vibe_prefs` / `lang` 选用，1 是英文，2 是简体中文。图上的字必须有中文一张、英文一张，由同一个 `lang` 切换。图和文字框分开查，英文图正确不能代替文字框。工程没有界面时写「屏幕双语不适用」。

未通过：清点表里还有只有一种语言的文字；有两种字符串但没有按 `lang` 选用；有界面但没有中英文切换；开机先弹出语言选择页，而不是按已保存的 `lang` 进入主界面；某张会显示的图上有字，却没有另一种语言的图。默认隐藏、稍后会显示的图同样算。会 `set_text` 的字在生成后的 `*.execution.json` 里缺少英文字母、数字或实际标点，也未通过。只看 `charset.txt` 不够。没有中英文切换时，改法是迁入 [references/language-page](references/language-page/README.md) 里的出厂语言选择，由 Boot 键进入。

设备上开机直接按已保存的 `lang` 进入主界面，不先弹出语言页。按一下 Boot 键进入语言页后，选英文时文字框里的英文要能读；再选中文，汉字仍然正常。两次选择都要把 `lang` 写回 `vibe_prefs`。编译成功不能代替这一步。`vibe_prefs/lang` 已经是 1 或 2 时仍弹出语言页，这一项未通过。

日志、协议字段、调试串口和听得见但看不见的提示音不算。开局语言页上的 `English` 和「简体中文」保持原文。

## 4. 列出结果并询问

用报告模板输出。未通过放前面，每一项写证据文件和将使用的改法。已通过放后面，用一句话说明满足了哪条。分类放在最前。写明参考资料是当前快照、刚更新过、作者保留旧快照，还是网络失败后沿用旧快照。

然后询问要修改哪几项。作者可以全做、只做其中几项，或先不改。没有明确同意之前停在这里，不复制工程，不构建。

全部通过时写「未通过：无」，询问是否还要整理成独立仓库并构建。作者不需要时，进入第 8 步收取 GitHub 网址。

## 5. 建立独立审查仓库

只在作者同意至少一项修改，或明确要求构建时执行。

不要把副本放进 vibe mode 仓库的 `projects/`。不要克隆 `esp-mosaico-vibe` 来当构建环境，也不要改任何已有 vibe mode 工作区。

在原目录同级新建 `<原目录名>-review`。目录名不得覆盖已有文件夹。该副本已存在时继续使用，不要再复制一次。复制时不要带 `build`、`build-*`、`managed_components`、`components/gen_bmgr_codes`、`.codex-runs`。手写源码，以及 `gen_bmgr_codes` 目录以外的 Board YAML，要保留。

此后所有修改和构建只针对这个独立副本。原 idea 目录保持不动。仓库形式按 [repairs/standalone.md](repairs/standalone.md)。依赖写在本仓库里，不使用上级目录的 `mosaico.py` 或 `submodule/`。

## 6. 一次改一项并复查

按作者点名的顺序，一次只做一项源码修改。这一阶段不运行 `idf.py`、不执行 `game build`、不做 IDF 配置。做完用第 3 步的同一条条件复查副本源码，把副本路径、做了什么和复查结果补进报告。不要并行修改。

做完一项并复查之后先停住，再询问是否继续。作者明确同意后才开始下一项。拒绝或没回答时停住，已完成的副本修改保留。没有下一项时，不要再用这段询问，进入第 7 步。作者跳过某一项时，说明该项未改、原因是作者跳过，再按同样的说法询问再下一项。

询问写进当次回复，并同步补进报告的「修改结果」。用这次的实际结果填写，包含下面四件事：

1. 这一项是否改成功。复查通过写成功；仍未通过或做不下去写未成功，并写出还差的证据。未成功不要说成成功。
2. 改了什么：副本里哪些文件、改了哪几处。写明原 idea 目录没有改。
3. 若还有下一项：写出下一项的名称。说明它是合入规范要求的修改，不影响已经构建完整的内容。原 idea 目录没有改。
4. 问是否继续改这一项。

可以这样说：

「这一项：<成功 / 未成功>。改了 `<副本路径>` 里的 <具体改动>。原 idea 目录没有改。
下一项是 <名称>。这是合入规范要求的修改，不影响已经构建完整的内容。是否继续？」

### NVS

保留 `0x210000` 之后的应用分区。把 `sysmeta`、`vibe_mode`、`nvs` 改成第 3 步的三行，整张表不重叠、不超出 Flash。删掉对 `sysmeta` 的擦除和用来「恢复设置」的 `nvs_flash_erase`。初始化失败时保留分区，不要格式化。应用自己的键写入名为 `nvs` 的分区。

开机只读取程序真正用到的 vibe mode 参数，只读打开 `sysmeta` / `vibe_prefs`。可同步的键是 `lang`、`brightness`、`timeout`、`rotate`、`haptics`。用到的才读。`brightness`、`timeout`、`rotate`、`haptics` 读不到或超出范围就用工程自己的默认值，不写回 `vibe_prefs`。没有用到的键不打开、不读取、不改写。已有界面时，语言算用到的参数：开机读取 `lang` 并直接进入主界面。只有用户在 Boot 键打开的语言页上选定语言后，才把 `lang` 写回 `vibe_prefs`。Vibe Mode 没有音量。

程序显示或使用音量时，把音量放在分区 `nvs`、命名空间 `device_prefs`、键 `volume`，类型 `u32`，范围 0–100。开机读取。没有这一键或超出范围时使用 80，并把 80 写入这一键。程序不用音量时不读写它。

不要整片擦除，也不要擦除 `sysmeta`。分区偏移变化不会搬走旧数据，需要保留时先告诉作者备份。不要删掉应用仍要使用的文件系统或资源分区，只挪开和上述三行冲突的项。这一项只改分区表和源码，不编译。

### vibe mode 版本

不要把副本放进 vibe mode 仓库，也不要通过 `../../submodule/esp-mosaico-utils` 使用工具。依赖改为本仓库的组件清单，或本仓库自己的子模块，并在 README 写明地址和提交。不要把 vibe mode 源码拷进 idea。

工程里若仍引用已删除的 `esp-mosaico-vibe-mode` 路径，或指向上级 vibe 仓库的 `MOSAICO_UTILS_ROOT`、`MOSAICO_BSP_ROOT`，改到本仓库内的依赖。

不执行 `mosaico.py recover`。不替换 `firmware/recovery/`，不更新 `vibe-mode.bin`，不烧录、不更新设备上的 vibe mode。不要整片擦除，不要擦除 `sysmeta`。作者另外要求安装 idea 时，也不要用 recover 代替安装。

分区布局相同的 idea 可以装到现有设备上。读不到 `vibe_prefs/lang` 时用工程自己的默认语言。这一项只改路径引用，不编译。

### 游戏引擎

从 `raylib-toolchain.json` 读取 `version`，不要写死旧数字。每一份声明了该引擎的 `idf_component.yml` 改成：

```yaml
espressif2022/raylib-lite-engine: "==<toolchain version>"
```

删掉 `override_path`，不要再指向 `submodule/raylib-lite-engine` 或任何本地引擎目录。

`CMakeLists.txt` 里把指向该子模块的 `RAYLIB_LITE_ENGINE_ROOT` 改成：

```cmake
if(DEFINED ENV{RAYLIB_LITE_ENGINE_ROOT})
    set(RAYLIB_LITE_ENGINE_ROOT "$ENV{RAYLIB_LITE_ENGINE_ROOT}")
else()
    set(RAYLIB_LITE_ENGINE_ROOT "")
endif()
```

不要保留指向上级 vibe 仓库的 `MOSAICO_UTILS_ROOT` 和 `MOSAICO_BSP_ROOT`。引擎使用 Registry 上的精确版本。不要把旧的 `gen_bmgr_codes` 拷回副本。手写且位于该目录以外的 Board YAML 保持原样。这一项只改依赖和 CMake，不编译。编译放在第 7 步，作者同意后再执行。

### 中英文

只走一条分支。语言键只用 `sysmeta` / `vibe_prefs` / `lang`。语言页用 [references/language-page](references/language-page/README.md) 里已经做好的出厂语言选择：去掉两行页脚后上下居中，字号不变。整页迁入该目录成品，不要重画，也不要从产测 `welcome_page` 再抄原始坐标。键的含义参照 [references/factory_locale.h](references/factory_locale.h)。不要复制产测工程的 onboarding 保存。

这一页只有 M 标志、`Choose Your Language`、「选择语言」，以及并排的 `English` 和「简体中文」。不要加返回键，不要加「之后可在设置里更改」或 `Change later in Settings.`，不要改成上下两张通栏按钮，也不要把「简体中文」写成「中文」。那是设置页，不是这一页。

开机读取 `vibe_prefs/lang`，按 1 或 2 直接进入原来的主界面，不要先弹出语言页。读不到合法值时用工程自己的默认语言，仍然直接进入主界面。在页面上按一下 Boot 键，进入这一页。点左边写入 `lang` = 1，点右边写入 `lang` = 2，写回 `sysmeta` / `vibe_prefs`，再回到原来的主界面并按新语言显示。保存失败时留在语言页，保留原来的 `lang`。不要擦除 `sysmeta`。

GSP 按该目录 README 接入 JSON、字体和 `hero_vibe-120.png`。Raylib 接入 `language-welcome.atlas` 和 `language_page.c`，图集保持未压缩。同时核对当前引擎的纹理槽配置与同时加载数量；切换时先释放旧纹理再加载新图。加载失败时留在语言页并保留原语言。纹理槽耗尽不是内存不足。编译成功不够，要在设备上验证：开机语言与 Vibe Mode 一致，Boot 键能进入语言页，改完后 Vibe Mode 的 `lang` 跟着变。

- 已有 GSP 或 LVGL 文字和字库：给每条可见文字补中英文，由 `lang` 选择。运行时要改的文字，对象上要有 `bind`、`bind_target` 为 `text`，以及 `font_charset_file`。用来切换的英文图保持 `hidden: true`，并加上 `bind` 和 `bind_target` 为 `visible`。`lang` 为 1 时显示英文图、隐藏中文图；为 2 时相反。中文原图不重画。没有 `bind` 时，编译器不会生成 `set_text` 或 `set_visible`。
- 同一条文字框会在中文和英文之间切换时，字体文件必须同时包含这页已有的汉字，以及英文运行时会用到的字母、数字和标点。只有汉字的字体把这些字画不出来，打包时就会从字库丢掉，设备上每个字母是一个小方框。语言页的 FactoryUI 有英文，但不要拿它替换其他页面的字体。新字符加入 `font_charset` 或字库生成范围。生成后打开 `build/esp-idf/main/gsp_gen_bundle/scene*/` 里的 `*.execution.json`，核对每个会 `set_text` 的字号：charset 里要有 `A–Z`、`a–z`、`0–9`，以及实际用到的空格、句号、逗号、撇号、问号、感叹号和连字符。已有切换就留在原处。没有切换时，迁入上面这一页，不要另画一页放进设置。
- 默认规则：开机用已保存的 `lang` 直接进入主界面。按一下 Boot 键才进入语言页，选定后把 `lang` 写回 Vibe Mode。`iris system-update` 不会清掉 `sysmeta`。不要擦除整个 `sysmeta`。语言页上的 `Choose Your Language`、「选择语言」、`English`、「简体中文」是固定文案，不要当成漏译去改。
- 改之前和复查时都使用第 3 步的清点表。场景里每一张图都要打开，包括 toast、弹层和贴纸。作者只同意了其中几张时，只补那几张；其余带字图片留在未通过里，逐张用下面的句子询问。不要因为首页图已经补完，就把这一项写成通过。
- 文字画在图片里，或现有字库缺字符、需要改字库才能显示另一种语言：不要问作者要不要画中英双语封面，也不要新做一张同时写着中文和英文的图。现有中文图保持不动。对每一张只有中文、没有英文版的图，用下面这句询问，把路径换成实际文件：

  「`<路径>` 上的字是画在图里的，目前只有中文，没有英文版。为它补一张英文图，拥有中文一张、英文一张，由语言设置切换？」

  一次可以列出全部未补的带字图片，每张各问一次。同意某一张，不表示同意另一张。

  作者同意后只补英文图，中文图不重画，由 `lang` 切换。不要只加翻译表就报通过。没有语言切换时，仍迁入上面那一页，由 Boot 键进入，不要放在开机第一屏。
- 没有界面：不新建页面。把该项改为已通过，说明「屏幕双语不适用」。

这一项只改界面源码或补英文图，不编译。

## 7. 询问是否在本机编译

作者点名的修改都做完，或没有需要改的源码时，先停住。按第 6 步已经问过的结果，汇总每一项是否成功、改了什么，写明副本路径和原 idea 目录未改。然后询问，大意是：

「点名的修改已经做完。成功的有：<项和改了什么>。未成功或跳过的有：<项和原因，没有则写无>。原 idea 目录没有改，副本在 `<路径>`。
接下来在本机做 IDF 配置和编译，用来确认这份副本能编过。这次只编译，不刷设备，不影响已经构建完整的内容。是否进行？」

作者明确同意后才开始。拒绝或没回答时，不运行 `idf.py`、`game prepare`、`game build`、`iris system-update`，直接进入第 8 步。只同意「确认能编过」时，不要刷设备。

同意编译后，只改审查副本，不改原 idea 目录。命令在独立仓库根目录执行。不要进入 vibe mode 仓库，不要使用 `projects/<目录名>` 这种路径。有没有 Raylib，都按下面做。

### 芯片目标

芯片目标固定为 `esp32s31`。产品合同 `compatibility.chip_target` 就是 `esp32s31`。优先使用 mosaico 的构建入口，它会按合同核对 `IDF_TARGET`。自己调用 `idf.py` 之前先设置 `IDF_TARGET=esp32s31`，不要沿用终端里已经存在的 `IDF_TARGET`。

### 可编过和可刷入

`idf.py build` 成功只说明应用程序能编过，不会生成可刷入的 Iris 固件。可刷入的包是 `build/<工程名>-system-update.irisfw`，由本仓库里的 `system-update-bundle` 生成。确认能编过时，在独立仓库根目录生成这个包，不要刷设备。

先设置 `IDF_TARGET=esp32s31`，不要沿用终端里已有的值。`ESP_IRIS_PYTHON` 指向本仓库准备的解释器。然后在仓库根目录构建：

```sh
idf.py -DIDF_TARGET=esp32s31 -DESP_IRIS_PYTHON=%ESP_IRIS_PYTHON% build system-update-bundle
```

成功的标志是 `build/<工程名>-system-update.irisfw` 存在且不为空。不要调用仓库外面的 `mosaico.py`，也不要进入 vibe mode 仓库。

### Windows 上的 configdep

在 Windows 上，`configdep` 默认打开。它把配置宏写成 `build/config/` 下的路径。宏名中的 `AUX`、`CON`、`PRN`、`NUL`、`COM1`、`LPT1` 会变成目录名。这些是 Windows 保留名，目录建不出来，报错类似 `cannot create .../aux/...cdep`。从 Linux 复制仓库不会造成这个问题。在 Windows 上从零建立、并编到带这类宏的依赖（例如 `esp_lvgl_adapter` 里的 `CONFIG_ESP_LVGL_ADAPTER_PARTIAL_AUX_IMG_CACHE`）时，同样会失败。

这时用同一条构建命令加上 `--no-configdep` 重编。不要为此改源码、`sdkconfig` 或分区表，也不要尝试创建该目录。没有这份报错时不要加这个参数。`configdep` 只影响增量重编，关掉之后固件内容不变。

```sh
idf.py --no-configdep -DIDF_TARGET=esp32s31 -DESP_IRIS_PYTHON=%ESP_IRIS_PYTHON% build system-update-bundle
```

### 分区表行名

分区表里的应用程序行名必须是 `main_app`，类型 `app`，子类型 `ota_0`，不能带 flags。偏移和大小保持现有布局，不要为了改名去挪分区。包内的应用镜像仍暂存为 `ota_0.bin`。行名写成 `ota_0` 时，`prepare_system_update.py` 会在写入前拒绝，报错是 `main_app must be a writable app/ota_0 partition`。编译前若审查副本不是这个行名，只改审查副本的分区表标签。

### USB CDC

ESP-Iris 打开数据链路时要求两路 USB CDC。若 `esp_iris_transport_usb.c` 因 `CFG_TUD_CDC >= 2` 编译失败，在审查副本的 `sdkconfig.defaults` 增加 `CONFIG_TINYUSB_CDC_COUNT=2`。已有的 `sdkconfig` 里如果是 1，`defaults` 不会把它改掉，需要同步改那份已生成的 `sdkconfig`，或删掉后重新配置。没有这份报错时不要改。

编译失败时把命令和错误写入报告，不要改回旧的 `override_path`，也不要改原目录。

### 装到已有 Vibe Mode 的设备

包已经生成，并且作者明确同意装机之后才执行。没有这次同意，停在已生成的包，进入第 8 步。

按独立仓库 README 里的装机步骤执行，在仓库根目录运行。不要把仓库挪进 vibe mode 的 `projects/`。

装机写入分区表、应用程序，以及声明的资源分区（例如 `ui_apps`）。打包时核对 `otadata`、`phy_init`、`sysmeta`、`vibe_mode`、`coredump` 的布局，但不把这些分区写进更新包；`nvs` 也不能作为资源分区打进去。日志里的 erasing 只擦除这次即将写入的扇区。

不要用 `idf.py flash`。那会写 bootloader 和 `ota_data`，并且不会写入 `ui_apps`。不要用 `mosaico.py recover` 代替这次安装，也不要替换 vibe-mode 固件。只改了应用程序、分区表和 `ui_apps` 都已经与设备一致时，可以用 `iris app-update`。它若要求先 recover，就改用上面的 `system-update`，不要去执行 recover。

## 8. 结束

编译结束或作者不做编译之后，说明原目录未改、独立副本在哪个路径。请作者把要公开的那一份推到 GitHub，并把仓库网址发回来。

收到网址后，先把 idea 名称和网址写入报告末尾。然后向这个数据库追加一行，不要新建别的 Notion 页面，也不要在检查或修改阶段写入：

https://app.notion.com/p/43233db3047c80d2a8e2e164450fd166?v=43233db3047c80929435000c74f10e58

数据库 ID 是 `43233db3047c80d2a8e2e164450fd166`。用 Notion API `POST https://api.notion.com/v1/pages`。令牌只从环境变量 `NOTION_TOKEN` 读取。不要把令牌写进文件、命令参数、报告或对话。请求头带 `Authorization: Bearer` 和 `Notion-Version: 2022-06-28`。列名按库里的现有名称填写：

- `idea 名称`：idea 名称
- `URL`：作者交回的 GitHub 网址
- `日期`：当天，格式 `YYYY-MM-DD`
- `路径`：独立副本的路径
- `类型`：报告「分类」里的 idea 类型，只写其中一个：工具实用、游戏娱乐、教育套件、通信互联、产测或演示、未判定。这一列是文本，不要改成选择。

同一条 GitHub 网址已经在库里时，不要再追加一行。写入成功后，在报告里写明已记入这个数据库。`NOTION_TOKEN` 没有设置，或接口返回错误时，保留报告里的名称和网址，写明没有记入 Notion 以及原因。不要为此改 idea，也不要请作者把令牌贴进对话。

## 停下来的情况

- 作者没给出 idea 路径：只提问。
- 作者说先不改：交出第 4 步的报告后停止。
- 作者还没回答「是否继续」下一项：不要开始下一项，也不要开始编译。
- 作者只同意确认能编过，或还没同意装机：不要执行 `iris system-update`、`iris app-update` 或 `idf.py flash`。
- 还没得到作者对「为这张中文图补一张英文图」的同意：不要绘制封面，也不要重画中文图。
- 复查仍失败：报告剩余证据，不要擅自换一种改法。
- 克隆或构建失败：保留已完成的副本修改，把命令和错误写入报告，不要改原目录来「补救」。
- 不要执行 `mosaico.py recover`，不要更新设备上的 vibe mode，也不要替换 recovery 固件包。
