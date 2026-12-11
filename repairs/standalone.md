# 改法：独立仓库

只在作者同意整理仓库之后使用。只改独立审查副本，不改原目录，也不把副本放进 vibe mode 仓库。改完用 [standards.md](../standards.md) 的独立仓库条件复查。

仓库形式对齐 [espressif/esp-idf](https://github.com/espressif/esp-idf) 的应用程序工程，不是 esp-mosaico-vibe 工作区，也不是 hello_world 模板或 Raylib 游戏工程。不要把工作区根上的 `mosaico.py`、`projects/`、`submodule/`、`tests/`、`.github`、`AGENTS.md`、`CLAUDE.md` 抄进 idea 仓库。别人只克隆这一份，就能在仓库根目录编出 Iris 包。

## 目录

根目录保留或补上：

- `README.md`
- `README_CN.md`
- `LICENSE`
- `CMakeLists.txt`
- `sdkconfig.defaults`
- `partitions.csv`
- `main/`
- `docs/`
- `.gitignore`

用子模块带上 `third_party/esp-mosaico-utils`，提交等于 `UPSTREAM.md` 里的 utils 提交。其中要有 `mosaico-tools/cmake/system_update.cmake` 和 `ESP-Iris/components/esp_iris/tools/esp_iris.py`。CMake 引入这份 `system_update.cmake`。不要把 vibe mode 固件源码拷进本仓库。

`.gitignore` 忽略 `build/`、`sdkconfig` 和 `managed_components/`。不提交生成物。

## 源码目录

`main/` 只留 `main.c` 和它的 `CMakeLists.txt`，外加一篇短的 `main/README.md`，说明这里只按顺序启动各组件。打包 `ui_apps` 的 CMake 跟界面组件走，不要留在 `main/`。

按职责拆成这些组件，目录名用 `app_` 前缀：

- `components/app_decision`：`decision_ui`、`decision_data`、`decision_locale`、`decision_art`
- `components/app_feedback`：`decision_feedback.c` 和 `decision_feedback_stub.c`
- `components/app_input`：`decision_device_input`
- `components/app_board`：`board_display`、`ui_bundle`、`iris_screen_mirror`

每个组件目录有 `CMakeLists.txt`，公开头文件放在该组件的 `include/`。没有源文件的 `components/` 不要为了凑目录而保留。

把仓库根上的 `pc/` 挪到 `components/app_decision/host/`。电脑预览继续编译界面组件的源文件，设备构建使用 `decision_feedback.c`，预览使用 `decision_feedback_stub.c`。

`app_decision` 里不碰硬件的文案和语言选择，加一个能在电脑上编译运行的测试，放在该组件的 `test/`。不要为此新建仓库根上的 `tests/`，也不要做设备测试。

仓库根上 `ui/` 里的场景、图片和字体留在原地，不要搬进组件。

两份 README 的目录说明改成上述结构。原有模块的对外行为不变，只改文件位置和依赖声明。

## 不要为了看起来像官方模板而改目录

- 若 `components/` 里只有 README、没有带 `CMakeLists.txt` 的组件，删掉这个目录，并删掉两份 README 里指向它的目录说明。
- 只要求 `sdkconfig.defaults`。工程已经使用 `sdkconfig.application.defaults` 时保留这一对。不要新增 `sdkconfig.uart.defaults` 或 `sdkconfig.usj.defaults`。
- 不要新增 `tools/quality/policy.json`、`AGENTS.md`、`game.sim.json`。不用 Raylib 的工程不要补 `app_game`、`tests/` 或 Raylib 依赖。

## README

写两份，内容对应。`README.md` 用英文，`README_CN.md` 用简体中文。两份开头互相链接。每份都写清楚：

- 这个程序做什么
- 硬件和芯片目标 `esp32s31`
- 需要的 ESP-IDF 版本
- 如何配置
- 如何准备本仓库使用的 `ESP_IRIS_PYTHON`
- 在本仓库根目录构建 `system-update-bundle`，得到 `build/<工程名>-system-update.irisfw`
- 如何安装到已经运行 Vibe Mode 的设备
- 许可证指向 `LICENSE`

这些命令不得要求先进入某个 vibe mode 仓库，也不得使用 `projects/<目录名>`。

## 依赖和代码

组件写在本仓库的 `idf_component.yml`，版本写精确版本。打包工具用上面的子模块，不使用上级目录的 `mosaico.py`。

删除指向上级目录的 `../../submodule/`、`MOSAICO_UTILS_ROOT` 和 `MOSAICO_BSP_ROOT`。

原有模块的对外行为不变，只改文件位置和依赖声明。命名方式前后一致。不把本机绝对路径写进源码、CMake 或文档。

复查写完后回到 [SKILL.md](../SKILL.md) 第 6 步。先说明这一项是否成功、改了什么，并询问是否继续；作者同意才改下一项。
