# MaterialCraft Bridge

Make PBR materials with the MaterialCraft app installed on Windows, macOS or Linux: materials from a photo or from values, cooking of Substance Designer .sbs and .mcraft packages into texture maps, portable .mcmat materials and 3D renders. Not affiliated with MaterialCraft or Storytold.

![MaterialCraft Bridge: example result](assets/screenshot.png)

Make materials with the MaterialCraft you already have installed on Windows, macOS or Linux (tested with 0.4.1 on Windows 11), the open-source, Substance Designer-class node-based material designer.

- **Create** PBR materials from a photo or texture (base colour, height from its brightness, a normal map, roughness and ambient occlusion from its tones) or from plain values (colour, roughness, metallic).
- **Cook** Substance Designer .sbs and MaterialCraft .mcraft packages into texture maps (png, jpg, tga, exr, 8 to 32 bits) with their exposed inputs set, for one package or many.
- **Convert** between .sbs and .mcraft and export portable .mcmat materials for TextureCraft.
- **Render** materials on a ball, rounded cube, sphere, plane or torus, and read the graphs, outputs and inputs of a package.
- **Advanced**: run any of MaterialCraft's engine commands and node tools, and open packages in the MaterialCraft app.

## Requirements

- **MaterialCraft** installed on Windows, macOS or Linux, with its command-line engine `materialcraft-cli` ([MaterialCraft releases](https://github.com/storytold/materialcraft/releases); on macOS also the separate `materialcraft-cli` zip). The plugin finds it in the standard install folders or on `PATH`; otherwise set its folder in the plugin settings.
- **Node.js 20 or later** on `PATH` (the plugin's MCP server runs with `node`).
- Claude Code or another Claude app that runs local MCP servers from plugins.

## Tools

| Tool | What it does |
| --- | --- |
| `create_material` | A PBR material from a photo or from values: maps, .mcmat, package |
| `cook_material` | Cook an .sbs or .mcraft package into maps with its inputs set |
| `export_material` | Cook many packages into maps, .mcmat or converted packages |
| `render_material` | Pictures of a material on 3D objects |
| `get_material_info` | Graphs, outputs, exposed inputs and import warnings |
| `list_materialcraft_catalog` | Engine commands, nodes, 3D scenes and formats |
| `run_materialcraft_commands` | Run any MaterialCraft engine command or node tool |
| `open_in_materialcraft` | Open packages in the MaterialCraft app |
| `get_materialcraft_status` | Check the MaterialCraft installation, version and nodes |

## Settings

All settings are optional; leave them empty to auto-detect.

| Setting | Title | Meaning |
| --- | --- | --- |
| `materialcraft_dir` | MaterialCraft folder | Install folder of MaterialCraft (or MaterialCraft.app on macOS). Leave empty to auto-detect: C:\Program Files\MaterialCraft, C:\Program Files\ArtCraft\MaterialCraft, /Applications/MaterialCraft.app, /usr/bin, /opt/materialcraft or PATH. |
| `materialcraft_cli` | materialcraft-cli executable (optional) | Only if materialcraft-cli is somewhere else, e.g. where you unzipped it. |

## What this plugin runs, reads and sends

- It starts one **local MCP server**: `node ${CLAUDE_PLUGIN_ROOT}/dist/bundle.cjs`. `dist/bundle.cjs` is the readable, unminified build of [jhonsu01/materialcraft-mcp-server](https://github.com/jhonsu01/materialcraft-mcp-server) version 1.0.2 (source code, tests and changelog are in that repository).
- The server runs the **MaterialCraft engine installed on your computer** (`materialcraft-cli`) as a child process, one private engine per job in a temporary folder that is deleted afterwards. Only with `open_in_materialcraft` does it start the MaterialCraft desktop app, to open files there; it never drives the app and opens no network socket.
- It **reads only the files you name** (absolute paths) and **writes new files only where you ask**, never overwriting an existing file unless you set `overwrite: true`.
- It makes **no network requests**, sends no telemetry and stores no data. Its environment variables are only the settings above (`MATERIALCRAFT_DIR`, `MATERIALCRAFT_CLI`).
- It installs nothing and runs no package manager: everything it needs is in this folder.

## Install

In Claude Code:

```
/plugin marketplace add jhonsu01/sunsam-plugins
/plugin install materialcraft-bridge@sunsam-plugins
```

The same connector is also available as a Claude Desktop extension (`.mcpb`), for Codex and DeepSeek Harness, and in the Sunsam Code marketplace: see [jhonsu01/materialcraft-mcp-server](https://github.com/jhonsu01/materialcraft-mcp-server).

## Support

Issues and questions: [https://github.com/jhonsu01/materialcraft-mcp-server/issues](https://github.com/jhonsu01/materialcraft-mcp-server/issues). Privacy: [PRIVACY.md](https://github.com/jhonsu01/sunsam-plugins/blob/main/PRIVACY.md).

## License

Apache-2.0. MaterialCraft is an open-source project by Storytold (MIT or Apache-2.0). This plugin is a community project by Jhon Supelano; it is not affiliated with or endorsed by MaterialCraft, Storytold or Anthropic.
