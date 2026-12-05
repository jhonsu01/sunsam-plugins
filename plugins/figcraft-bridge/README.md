# FigCraft Bridge

Design screens, web pages, components and icons with the FigCraft app installed on Windows, macOS or Linux: frames with auto layout, text, shapes and components with instances, a design review with automatic fixes, and export to PNG, JPG, SVG, PDF and WEBP. Not affiliated with FigCraft or Storytold.

![FigCraft Bridge: example result](assets/screenshot.png)

Design user interfaces with the FigCraft you already have installed on Windows, macOS or Linux (tested with 0.19.0 on Windows 11), the open-source, Figma-class interface design tool.

- **Create** screens, web pages, banners and icons from a tree of layers: frames with auto layout (direction, gap, padding, alignment, hug / fill sizing), text with fonts and weights, rectangles, ellipses, polygons, stars, lines and vectors, and components with copies (instances) that keep following them and carry their own text.
- **Edit** existing .figcraft files (and .fig, .sketch, .penpot or .svg, imported best effort): set properties of layers by name, change texts, find and replace, add layers or component copies, delete or rename layers.
- **Review** every design: spacing, radii, type, colour, contrast and naming, with a score out of 100 and automatic fixes.
- **Export** each top-level frame as PNG, JPG, SVG, PDF or WEBP, convert imported files to editable .figcraft, and look at frames as pictures.
- **Advanced**: run any of FigCraft's engine commands and open designs in the FigCraft app.

## Requirements

- **FigCraft** installed on Windows, macOS or Linux, with its command-line engine `figcraft-cli` ([FigCraft releases](https://github.com/storytold/figcraft/releases); on macOS also the separate `figcraft-cli` zip). The plugin finds it in the standard install folders or on `PATH`; otherwise set its folder in the plugin settings.
- **Node.js 20 or later** on `PATH` (the plugin's MCP server runs with `node`).
- Claude Code or another Claude app that runs local MCP servers from plugins.

## Tools

| Tool | What it does |
| --- | --- |
| `create_design` | Design screens and components: frames, auto layout, text, shapes, instances |
| `edit_design` | Change layers, texts and components of a design and save a copy |
| `export_design` | Export frames as PNG, JPG, SVG, PDF, WEBP or convert to .figcraft |
| `review_design` | Design review with a score, findings and automatic fixes |
| `get_design_info` | Pages, frames, layer tree, components, styles and fonts |
| `render_design` | Pictures of a page or of given frames |
| `list_figcraft_catalog` | Engine commands, layer types, properties and formats |
| `run_figcraft_commands` | Run any FigCraft engine command on a new or opened design |
| `open_in_figcraft` | Open designs in the FigCraft app |
| `get_figcraft_status` | Check the FigCraft installation, version and commands |

## Settings

All settings are optional; leave them empty to auto-detect.

| Setting | Title | Meaning |
| --- | --- | --- |
| `figcraft_dir` | FigCraft folder | Install folder of FigCraft (or FigCraft.app on macOS). Leave empty to auto-detect: C:\Program Files\FigCraft, C:\Program Files\ArtCraft\FigCraft, /Applications/FigCraft.app, /usr/bin, /opt/figcraft or PATH. |
| `figcraft_cli` | figcraft-cli executable (optional) | Only if figcraft-cli is somewhere else, e.g. where you unzipped it. |

## What this plugin runs, reads and sends

- It starts one **local MCP server**: `node ${CLAUDE_PLUGIN_ROOT}/dist/bundle.cjs`. `dist/bundle.cjs` is the readable, unminified build of [jhonsu01/figcraft-mcp-server](https://github.com/jhonsu01/figcraft-mcp-server) version 1.0.1 (source code, tests and changelog are in that repository).
- The server runs the **FigCraft engine installed on your computer** (`figcraft-cli`) as a child process, one private engine per job in a temporary folder that is deleted afterwards. Only with `open_in_figcraft` does it start the FigCraft desktop app, to open files there; it never drives the app and opens no network socket.
- It **reads only the files you name** (absolute paths) and **writes new files only where you ask**, never overwriting an existing file unless you set `overwrite: true`.
- It makes **no network requests**, sends no telemetry and stores no data. Its environment variables are only the settings above (`FIGCRAFT_DIR`, `FIGCRAFT_CLI`).
- It installs nothing and runs no package manager: everything it needs is in this folder.

## Install

In Claude Code:

```
/plugin marketplace add jhonsu01/sunsam-plugins
/plugin install figcraft-bridge@sunsam-plugins
```

The same connector is also available as a Claude Desktop extension (`.mcpb`), for Codex and DeepSeek Harness, and in the Sunsam Code marketplace: see [jhonsu01/figcraft-mcp-server](https://github.com/jhonsu01/figcraft-mcp-server).

## Support

Issues and questions: [https://github.com/jhonsu01/figcraft-mcp-server/issues](https://github.com/jhonsu01/figcraft-mcp-server/issues). Privacy: [PRIVACY.md](https://github.com/jhonsu01/sunsam-plugins/blob/main/PRIVACY.md).

## License

Apache-2.0. FigCraft is an open-source project by Storytold (MIT or Apache-2.0). This plugin is a community project by Jhon Supelano; it is not affiliated with or endorsed by FigCraft, Storytold or Anthropic.
