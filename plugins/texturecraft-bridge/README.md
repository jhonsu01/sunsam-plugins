# TextureCraft Bridge

Texture 3D models with the TextureCraft app installed on Windows, macOS or Linux: fills, procedural patterns, built-in materials, projected pictures and decals on your meshes, baked mesh maps, and texture export for glTF, Unreal, Unity, Blender and Godot with the mesh. Not affiliated with TextureCraft or Storytold.

![TextureCraft Bridge: example result](assets/screenshot.png)

Texture 3D models with the TextureCraft you already have installed on Windows, macOS or Linux (tested with 0.6.1 on Windows 11), the open-source, Substance Painter-class 3D texture painter.

- **Texture** built-in meshes, your glb, gltf, fbx, obj, usd, abc, ply or stl files, or .tcraft projects with layers: fills (colour, roughness, metallic, procedural patterns such as grunge on height), built-in materials (metals, woods, plastics, rust...) or .tcmat / .mcmat / .mcraft files, projected pictures and decals.
- **Bake** mesh maps (ambient occlusion, curvature, thickness, normals) on the GPU when there is one.
- **Export** textures with engine presets (glTF PBR, Unreal, Unity HDRP / Standard, Blender, Godot, OpenPBR, separate maps) and the mesh with its textures (glb, obj, usdz, usda, usdc).
- **Render** the model from any angle, real-time or path traced, or its UV layout.
- **Advanced**: run any of TextureCraft's engine commands and open projects in the TextureCraft app.

## Requirements

- **TextureCraft** installed on Windows, macOS or Linux, with its command-line engine `texturecraft-cli` ([TextureCraft releases](https://github.com/storytold/texturecraft/releases); on macOS also the separate `texturecraft-cli` zip). The plugin finds it in the standard install folders or on `PATH`; otherwise set its folder in the plugin settings.
- **Node.js 20 or later** on `PATH` (the plugin's MCP server runs with `node`).
- Claude Code or another Claude app that runs local MCP servers from plugins.

## Tools

| Tool | What it does |
| --- | --- |
| `texture_model` | Texture a mesh: fills, patterns, materials, pictures, decals, baking |
| `export_textures` | Export textures with engine presets and the mesh (glb, obj, usdz) |
| `render_model` | Pictures of a model from several angles or its UV view |
| `get_model_info` | Mesh, texture sets, baked maps and layers |
| `list_texturecraft_catalog` | Engine commands, materials, patterns, presets and meshes |
| `run_texturecraft_commands` | Run any TextureCraft engine command on a new or opened project |
| `open_in_texturecraft` | Open projects and meshes in the TextureCraft app |
| `get_texturecraft_status` | Check the TextureCraft installation, version and commands |

## Settings

All settings are optional; leave them empty to auto-detect.

| Setting | Title | Meaning |
| --- | --- | --- |
| `texturecraft_dir` | TextureCraft folder | Install folder of TextureCraft (or TextureCraft.app on macOS). Leave empty to auto-detect: C:\Program Files\TextureCraft, C:\Program Files\ArtCraft\TextureCraft, /Applications/TextureCraft.app, /usr/bin, /opt/texturecraft or PATH. |
| `texturecraft_cli` | texturecraft-cli executable (optional) | Only if texturecraft-cli is somewhere else, e.g. where you unzipped it. |

## What this plugin runs, reads and sends

- It starts one **local MCP server**: `node ${CLAUDE_PLUGIN_ROOT}/dist/bundle.cjs`. `dist/bundle.cjs` is the readable, unminified build of [jhonsu01/texturecraft-mcp-server](https://github.com/jhonsu01/texturecraft-mcp-server) version 1.0.1 (source code, tests and changelog are in that repository).
- The server runs the **TextureCraft engine installed on your computer** (`texturecraft-cli`) as a child process, one private engine per job in a temporary folder that is deleted afterwards. Only with `open_in_texturecraft` does it start the TextureCraft desktop app, to open files there; it never drives the app and opens no network socket.
- It **reads only the files you name** (absolute paths) and **writes new files only where you ask**, never overwriting an existing file unless you set `overwrite: true`.
- It makes **no network requests**, sends no telemetry and stores no data. Its environment variables are only the settings above (`TEXTURECRAFT_DIR`, `TEXTURECRAFT_CLI`).
- It installs nothing and runs no package manager: everything it needs is in this folder.

## Install

In Claude Code:

```
/plugin marketplace add jhonsu01/sunsam-plugins
/plugin install texturecraft-bridge@sunsam-plugins
```

The same connector is also available as a Claude Desktop extension (`.mcpb`), for Codex and DeepSeek Harness, and in the Sunsam Code marketplace: see [jhonsu01/texturecraft-mcp-server](https://github.com/jhonsu01/texturecraft-mcp-server).

## Support

Issues and questions: [https://github.com/jhonsu01/texturecraft-mcp-server/issues](https://github.com/jhonsu01/texturecraft-mcp-server/issues). Privacy: [PRIVACY.md](https://github.com/jhonsu01/sunsam-plugins/blob/main/PRIVACY.md).

## License

Apache-2.0. TextureCraft is an open-source project by Storytold (MIT or Apache-2.0). This plugin is a community project by Jhon Supelano; it is not affiliated with or endorsed by TextureCraft, Storytold or Anthropic.
