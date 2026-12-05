# AniCraft Bridge

Make 2D animations with the AniCraft app installed on Windows, macOS or Linux: layers of shapes and text with eased keyframe tweens, edits of .anicraft and Animate .fla files, and export to GIF, MP4, WebM, animated PNG / WebP, HTML, Lottie and sprite sheets. Not affiliated with AniCraft or Storytold.

![AniCraft Bridge: example result](assets/screenshot.png)

Animate with the AniCraft you already have installed on Windows, macOS or Linux (tested with 0.3.0 on Windows 11), the open-source, Animate-class 2D animation studio.

- **Create** animations: a stage (size, frame rate, colour) and layers of rectangles, ellipses, stars, polygons, lines, SVG paths and text, each with keyframes that move, scale, rotate and fade it with eased tweens (Quad, Cubic, Back, Bounce, Elastic...).
- **Edit** existing .anicraft documents and Animate .fla / .xfl files: stage, add, delete, rename, hide or show layers, or run any command.
- **Export** to GIF, MP4, WebM, animated PNG and WebP, a self-contained HTML page, Lottie JSON, a frame as PNG or SVG, PNG or SVG sequences and sprite sheets.
- **Look** at any frame as a picture, and read the layers, keyframes and tweens of a document.
- **Advanced**: run any of AniCraft's engine commands and open animations in the AniCraft app.

## Requirements

- **AniCraft** installed on Windows, macOS or Linux, with its command-line engine `anicraft-cli` ([AniCraft releases](https://github.com/storytold/anicraft/releases); on macOS also the separate `anicraft-cli` zip). The plugin finds it in the standard install folders or on `PATH`; otherwise set its folder in the plugin settings.
- **Node.js 20 or later** on `PATH` (the plugin's MCP server runs with `node`).
- Claude Code or another Claude app that runs local MCP servers from plugins.

## Tools

| Tool | What it does |
| --- | --- |
| `create_animation` | Animate shapes and text with keyframes and eased tweens |
| `edit_animation` | Change the stage and layers of an animation and save a copy |
| `export_animation` | Export to GIF, MP4, WebM, APNG, WebP, HTML, Lottie, frames, sprites |
| `render_frames` | Pictures of frames of an animation |
| `get_animation_info` | Stage, frame rate, layers, keyframes, tweens and library |
| `list_anicraft_catalog` | Engine commands, shapes, eases, templates and formats |
| `run_anicraft_commands` | Run any AniCraft engine command on a new or opened animation |
| `open_in_anicraft` | Open animations in the AniCraft app |
| `get_anicraft_status` | Check the AniCraft installation, version and commands |

## Settings

All settings are optional; leave them empty to auto-detect.

| Setting | Title | Meaning |
| --- | --- | --- |
| `anicraft_dir` | AniCraft folder | Install folder of AniCraft (or AniCraft.app on macOS). Leave empty to auto-detect: C:\Program Files\AniCraft, C:\Program Files\ArtCraft\AniCraft, /Applications/AniCraft.app, /usr/bin, /opt/anicraft or PATH. |
| `anicraft_cli` | anicraft-cli executable (optional) | Only if anicraft-cli is somewhere else, e.g. where you unzipped it. |

## What this plugin runs, reads and sends

- It starts one **local MCP server**: `node ${CLAUDE_PLUGIN_ROOT}/dist/bundle.cjs`. `dist/bundle.cjs` is the readable, unminified build of [jhonsu01/anicraft-mcp-server](https://github.com/jhonsu01/anicraft-mcp-server) version 1.0.0 (source code, tests and changelog are in that repository).
- The server runs the **AniCraft engine installed on your computer** (`anicraft-cli`) as a child process, one private engine per job in a temporary folder that is deleted afterwards. Only with `open_in_anicraft` does it start the AniCraft desktop app, to open files there; it never drives the app and opens no network socket.
- It **reads only the files you name** (absolute paths) and **writes new files only where you ask**, never overwriting an existing file unless you set `overwrite: true`.
- It makes **no network requests**, sends no telemetry and stores no data. Its environment variables are only the settings above (`ANICRAFT_DIR`, `ANICRAFT_CLI`).
- It installs nothing and runs no package manager: everything it needs is in this folder.

## Install

In Claude Code:

```
/plugin marketplace add jhonsu01/sunsam-plugins
/plugin install anicraft-bridge@sunsam-plugins
```

The same connector is also available as a Claude Desktop extension (`.mcpb`), for Codex and DeepSeek Harness, and in the Sunsam Code marketplace: see [jhonsu01/anicraft-mcp-server](https://github.com/jhonsu01/anicraft-mcp-server).

## Support

Issues and questions: [https://github.com/jhonsu01/anicraft-mcp-server/issues](https://github.com/jhonsu01/anicraft-mcp-server/issues). Privacy: [PRIVACY.md](https://github.com/jhonsu01/sunsam-plugins/blob/main/PRIVACY.md).

## License

Apache-2.0. AniCraft is an open-source project by Storytold (MIT or Apache-2.0). This plugin is a community project by Jhon Supelano; it is not affiliated with or endorsed by AniCraft, Storytold or Anthropic.
