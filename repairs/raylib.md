# 改法：游戏引擎迁移到 Registry

只在作者同意迁移之后使用。只改独立审查副本，不改原目录。副本里本来就没有旧的 `build` 和 `components/gen_bmgr_codes`。一次做完下面的源码编辑，然后用 [standards.md](../standards.md) 的游戏引擎条件复查副本。不要在这里编译。全部修改完成后，按 SKILL 第 7 步询问，作者同意才做 IDF 配置和编译。

版本以 [references/raylib-toolchain.json](../references/raylib-toolchain.json) 的 `version` 为准，写成 `==` 精确版本。不要写成本文件里的旧数字。

## 改依赖

找到每一份声明了 Raylib 引擎的 `idf_component.yml`。改成只有精确版本，删掉 `override_path`：

```yaml
espressif2022/raylib-lite-engine: "==<toolchain version>"
```

不要再添加指向 `submodule/raylib-lite-engine` 或任何本地引擎目录的 `override_path`。

## 改引擎根路径

`CMakeLists.txt` 里如果把 `RAYLIB_LITE_ENGINE_ROOT` 设成 `submodule/raylib-lite-engine`，改成只接受外部传入的工具目录：

```cmake
if(DEFINED ENV{RAYLIB_LITE_ENGINE_ROOT})
    set(RAYLIB_LITE_ENGINE_ROOT "$ENV{RAYLIB_LITE_ENGINE_ROOT}")
else()
    set(RAYLIB_LITE_ENGINE_ROOT "")
endif()
```

不要保留指向上级 vibe 仓库的 `MOSAICO_UTILS_ROOT` 和 `MOSAICO_BSP_ROOT`。依赖放在本仓库的组件清单或本仓库的子模块里。

## 重新生成 Board 配置

不要把旧的 `gen_bmgr_codes` 拷回副本，也不要另存一份 `.before-move`。手写且位于该目录之外的 Board YAML 保持原样。构建时按新引擎路径重新生成 Board 配置。

## 编译

不要在依赖改完后立刻编译。作者在 SKILL 第 7 步同意确认能编过之后，在独立仓库根目录按 README 编译。不要调用上级 vibe mode 仓库里的 `mosaico.py`。这条只确认能编过，不刷设备。装机要另一次同意，并按第 7 步执行。构建失败时把错误写入报告，不要改回 `override_path`。
