# Parametric CAD Bridge

Model parametric 3D parts with the SolidCraft CAD app installed on Windows, macOS or Linux: parameters and features (boxes, cylinders, holes, fillets, shells, sketches, patterns), edits by parameter, STEP, STL, 3MF, OBJ and GLB export, measurements and pictures. Not affiliated with SolidCraft or Tangency Labs.

![Parametric CAD Bridge: example result](assets/screenshot.png)

Model parts with the SolidCraft you already have installed on Windows, macOS or Linux (tested with 0.55.0 on Windows 11), the open-source parametric 3D CAD program by Tangency Labs.

- **Create** parametric parts: named parameters (millimetres, degrees, expressions such as "L/2 - 10") and features run as one all-or-nothing batch: boxes, cylinders, holes, fillets, chamfers, shells, sketches with extrudes and revolves, patterns and mirrors.
- **Check** the work: volume, area, mass and bounding box of each body after every build, and pictures from standard views (iso, front, top, side...).
- **Edit** .sc designs and STEP parts by their parameters (the model rebuilds) and add features, saving a copy.
- **Export** to STEP, STL, 3MF, OBJ and GLB, and convert STL meshes to STEP solids.
- **Advanced**: read SolidCraft's modelling guide, run any of its engine commands and open designs in the SolidCraft app.

## Requirements

- **SolidCraft** installed on Windows, macOS or Linux, with its command-line engine `solidcraft-cli` ([SolidCraft releases](https://github.com/tangency-labs/solidcraft/releases); on macOS also the separate `solidcraft-cli` zip). The plugin finds it in the standard install folders or on `PATH`; otherwise set its folder in the plugin settings.
- **Node.js 20 or later** on `PATH` (the plugin's MCP server runs with `node`).
- Claude Code or another Claude app that runs local MCP servers from plugins.

## Tools

| Tool | What it does |
| --- | --- |
| `create_part` | Model a parametric part from parameters and features; measure it |
| `edit_part` | Change parameters or add features to a design and save a copy |
| `export_part` | Convert designs to STEP, STL, 3MF, OBJ, GLB; STL to STEP |
| `render_part` | Pictures of a part from standard views |
| `get_part_info` | Parameters, features, bodies, volume, mass and bounding box |
| `list_solidcraft_catalog` | Modelling guide, engine commands, views and formats |
| `run_solidcraft_commands` | Run any SolidCraft engine command on a new or opened design |
| `open_in_solidcraft` | Open designs in the SolidCraft app |
| `get_solidcraft_status` | Check the SolidCraft installation and version |

## Settings

All settings are optional; leave them empty to auto-detect.

| Setting | Title | Meaning |
| --- | --- | --- |
| `solidcraft_dir` | SolidCraft folder | Install folder of SolidCraft (or SolidCraft.app on macOS). Leave empty to auto-detect: C:\Program Files\SolidCraft, C:\Program Files\ArtCraft\SolidCraft, /Applications/SolidCraft.app, /usr/bin, /opt/solidcraft or PATH. |
| `solidcraft_cli` | solidcraft-cli executable (optional) | Only if solidcraft-cli is somewhere else, e.g. where you unzipped it. |

## What this plugin runs, reads and sends

- It starts one **local MCP server**: `node ${CLAUDE_PLUGIN_ROOT}/dist/bundle.cjs`. `dist/bundle.cjs` is the readable, unminified build of [jhonsu01/parametric-cad-mcp-server](https://github.com/jhonsu01/parametric-cad-mcp-server) version 1.0.1 (source code, tests and changelog are in that repository).
- The server runs the **SolidCraft engine installed on your computer** (`solidcraft-cli`) as a child process, one private engine per job in a temporary folder that is deleted afterwards. Only with `open_in_solidcraft` does it start the SolidCraft desktop app, to open files there; it never drives the app and opens no network socket.
- It **reads only the files you name** (absolute paths) and **writes new files only where you ask**, never overwriting an existing file unless you set `overwrite: true`.
- It makes **no network requests**, sends no telemetry and stores no data. Its environment variables are only the settings above (`SOLIDCRAFT_DIR`, `SOLIDCRAFT_CLI`).
- It installs nothing and runs no package manager: everything it needs is in this folder.

## Install

In Claude Code:

```
/plugin marketplace add jhonsu01/sunsam-plugins
/plugin install parametric-cad-bridge@sunsam-plugins
```

The same connector is also available as a Claude Desktop extension (`.mcpb`), for Codex and DeepSeek Harness, and in the Sunsam Code marketplace: see [jhonsu01/parametric-cad-mcp-server](https://github.com/jhonsu01/parametric-cad-mcp-server).

## Support

Issues and questions: [https://github.com/jhonsu01/parametric-cad-mcp-server/issues](https://github.com/jhonsu01/parametric-cad-mcp-server/issues). Privacy: [PRIVACY.md](https://github.com/jhonsu01/sunsam-plugins/blob/main/PRIVACY.md).

## License

Apache-2.0. SolidCraft is an open-source project by Tangency Labs (MIT or Apache-2.0). This plugin is a community project by Jhon Supelano; it is not affiliated with or endorsed by SolidCraft, Tangency Labs or Anthropic. The SolidCraft name is used only to say which app this plugin works with; the plugin does not use the SolidCraft logo or icon.
