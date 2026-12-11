# 出厂语言选择

这一页的画面与出厂固件第一次启动的语言选择相同，不是设置里的语言页。idea 开机不显示这一页。开机读取 `sysmeta` / `vibe_prefs` / `lang` 后直接进入主界面。在页面上按一下 Boot 键才进入这一页。

画面只有：M 标志、`Choose Your Language`、「选择语言」、并排的 `English` 和「简体中文」。没有返回键，没有「之后可在设置里更改」这两行小字，也没有「界面语言与 Vibe Mode 同步」。

去掉页脚后，剩余元素上下居中，行距略拉开。字号与出厂首页相同：标题 28，按钮 24。使用时整页迁入本目录成品，不要按描述重画，也不要从产测 `welcome_page` 再抄原始坐标。

## GSP

把 `gsp/language_page.json` 接到 idea 的 `ui/main.json` 的 `objects` 末尾。插入下标是 N 时，里面每个大于等于 0 的 `parent` 都加上 N。

同时复制：

- `fonts/` 到 idea 的 `ui/fonts/`
- `assets/hero_vibe-120.png` 到 idea 的 `ui/assets/hero_vibe-120.png`

点左边写入 `sysmeta` / `vibe_prefs` / `lang` = 1，点右边写入 2，然后进入原来的主界面。不要写 onboarding。

## Raylib

把 `raylib/assets_src/language-welcome.png` 和 `language-welcome-atlas.json` 放进 `assets_src/`，并在 `game_assets.json` 登记为 `language-welcome.atlas`。图集保持未压缩。`LoadTexture` 不接受块压缩。

绘制和点击用 `raylib/language_page.c`。返回值 1 是英文，2 是简体中文。

### 纹理资源

接入前先读当前引擎的纹理槽配置，再数这个 idea 同时会加载多少张纹理。槽数以工程当时的引擎配置为准。某次配置是 12，不要写成所有版本的固定限制。

语言页加上封面、关卡图等之后，同时驻留的纹理不能超过这个槽数。页面切换时先释放不再使用的纹理，再加载新资源，给新图留出槽位。不要在槽已满时先 `LoadTexture` 再释放旧图。

`LoadTexture` 返回无效纹理，或语言保存失败时：停在可操作的选择页，保留原来的 `lang`，不要进入主界面。把失败原因写入报告。不要只看剩余内存；纹理槽耗尽和内存不足是两件事。

编译成功不能证明切换可用。要在设备上分别验证：中文切英文、英文切中文、重启后能读到刚保存的语言。
