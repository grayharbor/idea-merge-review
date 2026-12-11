# Idea Merge Review

[中文说明](README_CN.md)

Version 1.1 of an agent skill that reviews an ESP-Mosaico idea and turns the accepted copy into a standalone repository. The copy builds an Iris package, `build/<project>-system-update.irisfw`, from its own root.

The procedure is [SKILL.md](SKILL.md). Pass conditions are in [standards.md](standards.md). Fixes are in [repairs/](repairs/). When those two disagree, `SKILL.md` wins.

## What it checks

- NVS layout, and `nvs/device_prefs/volume` when the program uses volume
- The Vibe Mode utils commit recorded in [references/UPSTREAM.md](references/UPSTREAM.md)
- Chinese and English text, including the saved language at boot
- The Raylib pin, or a note that the project does not use that engine
- A standalone layout: English and Chinese READMEs, license, build from the repository root, and no dependency on a parent Vibe Mode checkout

The check is read-only. The agent edits only the review copy, and only after you name the items to change. It finishes one item, reports the result, and waits before the next. Compiling and installing on a device are separate consents.

## Layout

```text
SKILL.md              procedure
standards.md          pass conditions
report-template.md    review report
repairs/              one fix for each failed check
references/           snapshot used as the standard
scripts/              refresh the snapshot from upstream
```

`references/` is the only standard. The agent does not take partition tables, firmware manifests, or language pages from another checkout on the machine.

## Refresh the snapshot

From this directory:

```sh
python scripts/refresh_references.py --check
```

`status=current` means the local snapshot matches the utils commit locked by `esp-mosaico/esp-mosaico-vibe` on `main`. When the result is `status=behind`, the agent asks before running `python scripts/refresh_references.py`. The script updates the partition table, recovery manifest, Raylib toolchain file, and `UPSTREAM.md`. It does not download a firmware binary, and it does not change the language page.

## Record

After you send back the idea's GitHub URL, the agent appends one row to the Notion database named in `SKILL.md`. The token is read only from the `NOTION_TOKEN` environment variable. Do not put the token in a file or in the chat.
