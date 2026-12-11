# 通过条件

只用于判断。怎么改写在 `repairs/`，检查阶段不要执行那些步骤。

分区以 [references/partitions.csv](references/partitions.csv) 为准。vibe mode 版本以 [references/UPSTREAM.md](references/UPSTREAM.md) 的 utils 提交为准。这是 skill 文件夹里的快照，不是电脑上另一个仓库的当前文件。

## 分类

始终输出，单独不构成失败。每条分类都要写出依据文件。证据不足写「未判定」，不要猜。

拓展子板：

- 无：源码没有子板槽、EEPROM 板类型或扩展 I2C 访问。
- 有：写明左槽、右槽或未区分槽，并写具体类型。
- 教育套件对照 `EDU_MOD_*`：按键、触摸、舵机、RGB 矩阵、编码器、N20、红外、灯环。
- 标准子板对照 `mosaico_board_type_t`：手柄、平衡车、显示、相机、传感器、IO 扩展、TOF、矩阵灯、热成像、继电器、按键灯、交互。
- 源码出现 NFC 时单列，不并进上面的类型。

idea 类型，按主要行为选一个：工具实用、游戏娱乐、教育套件、通信互联、产测或演示。

## NVS

读取 idea 的 `partitions.csv`。下面三行必须同时成立，名字、类型、偏移和大小都要一致：

- `sysmeta`：`data, nvs`，偏移 `0xc000`，大小 `0x14000`
- `nvs`：`data, nvs`，偏移 `0x200000`，大小 `0x10000`
- `vibe_mode`：`app, test`，偏移 `0x20000`，大小 `0x1c0000`

任一不一致即未通过。名为 `nvs` 的分区落在 `0x9000` 也未通过。

代码里出现以下任一情况即未通过：

- `nvs_flash_erase`，或 `nvs_flash_erase_partition` 的目标是 `sysmeta`
- 把应用自己的键写入 `vibe_prefs` 或 `sysmeta` 里除只读设置以外的命名空间。例外只有一处：用户在 Boot 键打开的语言页上选定语言后，把 `vibe_prefs` / `lang` 写成 1 或 2。

应用只读 `sysmeta` / `vibe_prefs` 中自己真正用到的参数。可同步的键只有：`lang`（`u32`，1 英文，2 简体中文）、`brightness`（`u32`，20–100）、`timeout`（`u32` 秒）、`rotate`（`u32` 布尔）、`haptics`（`u32` 布尔）。源码没有使用的键被读取或改写，即未通过。已有界面时，语言算使用了的参数。开机读取 `lang` 并直接进入主界面，不弹出语言选择页。读不到或超出范围时用工程自己的默认值，并且不写回 `vibe_prefs`。用户按下 Boot 键进入语言页并选定语言后，才把 `lang` 写回 `vibe_prefs`。`shared` 里自己需要的字符串可以只读。Vibe Mode 没有音量键，不要到 `vibe_prefs` 里读音量。

程序显示或使用音量时，音量存在分区 `nvs`、命名空间 `device_prefs`、键 `volume`，类型 `u32`，范围 0–100。开机读取这一键。没有这个键，或数值超出 0–100，使用默认值 80，并把 80 写入这一键。程序不用音量时，不打开 `device_prefs`，也不读写 `volume`。

对照模板：[references/partitions.csv](references/partitions.csv)。应用在 `0x210000` 之后的分区可以不同，不因此失败。

## vibe mode 版本

目标 utils 提交写在 [references/UPSTREAM.md](references/UPSTREAM.md)。看本仓库自己声明的依赖提交或版本，不要看文件夹是不是放在 vibe mode 仓库里。

依赖在本仓库内，并且与快照一致，即通过。指向上级目录的 `submodule/`、仓库外面的 `mosaico.py`，或已删除的 `esp-mosaico-vibe-mode` 路径，未通过。离开本仓库就不能编出 `.irisfw`，也未通过。

## 独立仓库

审查副本必须是可以单独克隆、并在自己的根目录编出 Iris 包的仓库。形式对齐 [espressif/esp-idf](https://github.com/espressif/esp-idf) 的应用程序工程，不是 esp-mosaico-vibe 工作区，也不是 hello_world 模板或 Raylib 游戏工程：根目录有 `README.md`、`LICENSE`、`CMakeLists.txt`、`sdkconfig.defaults`、`partitions.csv`，`main/` 只保留启动入口。界面流程、文案数据、语言、按键、声音、显示和资源包分别放到 `components/` 下各自的组件里。每个组件目录有 `CMakeLists.txt`，公开头文件放在该组件的 `include/`。没有源文件的 `components/` 仍然不要为了凑目录而保留。说明放在 `docs/`，生成物写进 `.gitignore`。工作区根上的 `mosaico.py`、`projects/`、`submodule/`、`tests/`、`.github`、`AGENTS.md`、`CLAUDE.md` 不要抄进 idea 仓库。

本仓库用子模块带上 `esp-mosaico-utils`，提交等于 [references/UPSTREAM.md](references/UPSTREAM.md) 的 utils 提交。打包用其中的 `mosaico-tools` 和 `ESP-Iris`。CMake 引入 `mosaico-tools/cmake/system_update.cmake`。在仓库根目录、`IDF_TARGET=esp32s31` 且 `ESP_IRIS_PYTHON` 指向本仓库准备的解释器时，构建目标 `system-update-bundle`，得到 `build/<工程名>-system-update.irisfw`。这个解释器和工具都不指向另一份 vibe mode 工作区。

`README.md` 用英文、`README_CN.md` 用简体中文，两份内容对应。每份都要让只拿到这个仓库的人知道：这是什么、用什么硬件、需要哪一版 ESP-IDF、如何配置、如何在仓库根目录编出上述 Iris 包、如何安装到已经运行 Vibe Mode 的设备、许可证是什么。两份开头互相链接。

代码使用同一套命名和目录边界。不提交 `build/`、`sdkconfig` 和 `managed_components/`。不把本机绝对路径写进源码。缺 `README.md`、`README_CN.md`、许可证、打包工具，或必须进入 vibe mode 仓库才能编出 `.irisfw`，即未通过。两份 README 有一份缺少上面列出的内容，也未通过。

`firmware/recovery/`、`vibe-mode.bin` 和设备上的固件不作为通过条件。不因此要求更新 recovery 包，也不执行 `mosaico.py recover`。不要到 skill 文件夹以外去找“更新的”清单。

## 游戏引擎

工程没有 Raylib 依赖时，这一项不适用，写入已通过，说明写「不使用该引擎」。

使用引擎时，同时满足才通过：

- `idf_component.yml` 里的依赖是 `espressif2022/raylib-lite-engine`，版本为 [references/raylib-toolchain.json](references/raylib-toolchain.json) 的 `version`，写成 `==` 精确版本。
- 该依赖没有 `override_path`。
- 工程里没有把 `RAYLIB_LITE_ENGINE_ROOT`、头文件、源文件或 Board 路径指到 `submodule/raylib-lite-engine`。

任一 `override_path` 指向旧子模块，版本不是上述精确版本，或生成的 Board 代码仍引用该子模块，即未通过。

## 中英文

用户能在设备上看到的界面文字要有中文和英文。语言键能保存、文字能画出来、画在图里的字有对应的英文图，三件要同时成立。只保存了 `lang`，不能代替后两件。

满足下面一条即通过：

- 有成对文案：同一条界面文字能找到中文和英文，并且运行时按语言选用。语言来自 `sysmeta` / `vibe_prefs` / `lang`（1 英文，2 简体中文）或等价的单一开关。
- 工程没有界面。报告写「屏幕双语不适用」。这不算未通过。

未通过：

- 有界面，但可见文字只有一种语言。
- 有两种语言的字符串，却没有按 `lang` 或明确的语言开关选用。
- 有界面，但没有中英文切换。改法是迁入出厂语言选择页，开机不显示它；按一下 Boot 键才进入。
- 可见文字画在图片里，没有可替换的文字控件，也没有两种语言的图片。
- Raylib idea 接入语言页后，切换语言时 `LoadTexture` 失败、停在选择页，或只在一种语言下能进入主界面。编译成功不算通过。设备上必须能中文切英文、英文切中文，重启后读到已保存的语言。
- 会切换中英文的文字框，所用字体画不出英文字母、数字或实际用到的标点。`charset.txt` 里有这些字符不够。生成后的 `build/esp-idf/main/gsp_gen_bundle/scene*/` 下 `*.execution.json`，每个会 `set_text` 的字号，其 charset 里要有 `A–Z`、`a–z`、`0–9`，以及实际用到的空格、句号、逗号、撇号、问号、感叹号和连字符。字母不在里面，设备上就是小方框。英文图已经正确，不能代替文字框。
- 运行时要改的文字没有 `bind`、`bind_target` 为 `text` 和 `font_charset_file`，或用来切换的英文图没有 `bind`、`bind_target` 为 `visible`。没有 `bind` 时不会生成 `set_text` 或 `set_visible`。

设备上的通过标准：开机直接按已保存的 `vibe_prefs/lang` 进入主界面，不先弹出语言选择页。在页面上按一下 Boot 键进入语言页。选英文后，文字框里的英文能读，不只是图片上的字，并且 `lang` 已写回 Vibe Mode；再选中文，汉字仍然正常，`lang` 同样写回。编译成功不能代替这一步。`iris system-update` 不会清掉 `sysmeta`。读不到合法的 `lang` 时用工程自己的默认语言进入主界面，仍然不弹出语言页。不要靠擦除整个 `sysmeta` 来改变启动语言。

判断前先做可见内容清点，写进报告。不要抽样。

清点范围是用户最终能看到的内容，包含默认隐藏、点击、超时或状态变化之后才出现的内容。toast、弹层、贴纸、结果页都算。hidden 为真、并且没有任何代码把它或它的父对象设为可见的控件不算。

对每一条可见文字记录四列：出现在哪个界面、中文、英文、运行时如何按 lang 选用。场景 JSON 里的初始文字如果在用户能读到之前必定被 set_text 替换，记录替换后的文字，不要把占位中文再算成一条漏译。开局语言页上的 Choose Your Language、「选择语言」、English 和「简体中文」是这页的固定标签，保持原文，不算漏译。

场景引用的每一张图都要打开看像素，包括默认隐藏的图。图上没有字母或汉字，记为装饰，不算文字。图上有字，就按图片记录，不能用旁边的文字控件代替。只有中文、没有英文图，这一项未通过。清点表里还有空的英文或空的切换方式时，不得写通过。

作者同意补英文图只对问过的那些路径生效。补完后用同一张清点表再查一遍。新发现的带字图片仍然未通过。

日志、协议字段和调试串口不算界面文字。开局语言页的按钮原文是「English」和「简体中文」，不要改成「中文」。缺这组固定标签不算未通过。
