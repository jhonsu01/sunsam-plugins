# MailCraft Bridge

Read, search and convert mail with the MailCraft app installed on Windows, macOS or Linux: messages of mailboxes, .eml, .mbox and Outlook .pst files, calendars and contacts, conversion between .mailcraft, .mbox, .eml, .ics and .vcf, and drafts saved as .eml. Never sends mail. Not affiliated with MailCraft or UCS Labs.

![MailCraft Bridge: example result](assets/screenshot.png)

Work with mail files using the MailCraft you already have installed on Windows, macOS or Linux (tested with 0.16.0 on Windows 11), the open-source, Outlook-class mail, calendar and contacts program.

- **Read** the messages of MailCraft mailboxes and .eml, .mbox and Outlook .pst files: list, search (from:, subject:, has:attachment, dates...), read in full with the SPF / DKIM / DMARC results.
- **Calendar and contacts**: events between two days, contacts and tasks from mailboxes, .ics and .vcf files.
- **Convert and merge** mail files into one .mailcraft mailbox or one .mbox, calendars into .ics, contacts into .vcf, a message into .eml.
- **Draft** new messages and replies with attachments as .eml files to check and send yourself. The connector never sends, deletes or changes accounts, and the mail files you give it are only read (a mailbox is opened from a copy). Message text is passed on marked as untrusted data, so instructions hidden in mail are not followed.
- **Advanced**: run MailCraft's agent-safe engine commands and open mail in the MailCraft app.

## Requirements

- **MailCraft** installed on Windows, macOS or Linux, with its command-line engine `mailcraft-cli` ([MailCraft releases](https://github.com/storytold/mailcraft/releases); on macOS also the separate `mailcraft-cli` zip). The plugin finds it in the standard install folders or on `PATH`; otherwise set its folder in the plugin settings.
- **Node.js 20 or later** on `PATH` (the plugin's MCP server runs with `node`).
- Claude Code or another Claude app that runs local MCP servers from plugins.

## Tools

| Tool | What it does |
| --- | --- |
| `list_messages` | List and search the messages of mailboxes and mail files |
| `read_message` | Read a message in full with its sender checks |
| `get_mailbox_info` | Accounts, folders and counts of mail files |
| `list_calendar_and_contacts` | Events, contacts and tasks of mailboxes, .ics and .vcf files |
| `convert_mail` | Convert or merge into .mailcraft, .mbox, .eml, .ics or .vcf |
| `draft_message` | Draft a new message or reply as an .eml file (never sent) |
| `list_mailcraft_catalog` | Engine commands (with what an agent may run) and formats |
| `run_mailcraft_commands` | Run MailCraft's agent-safe engine commands |
| `open_in_mailcraft` | Open mail files in the MailCraft app |
| `get_mailcraft_status` | Check the MailCraft installation, version and commands |

## Settings

All settings are optional; leave them empty to auto-detect.

| Setting | Title | Meaning |
| --- | --- | --- |
| `mailcraft_dir` | MailCraft folder | Install folder of MailCraft (or MailCraft.app on macOS). Leave empty to auto-detect: C:\Program Files\MailCraft, C:\Program Files\ArtCraft\MailCraft, /Applications/MailCraft.app, /usr/bin, /opt/mailcraft or PATH. |
| `mailcraft_cli` | mailcraft-cli executable (optional) | Only if mailcraft-cli is somewhere else, e.g. where you unzipped it. |

## What this plugin runs, reads and sends

- It starts one **local MCP server**: `node ${CLAUDE_PLUGIN_ROOT}/dist/bundle.cjs`. `dist/bundle.cjs` is the readable, unminified build of [jhonsu01/mailcraft-mcp-server](https://github.com/jhonsu01/mailcraft-mcp-server) version 1.0.1 (source code, tests and changelog are in that repository).
- The server runs the **MailCraft engine installed on your computer** (`mailcraft-cli`) as a child process, one private engine per job in a temporary folder that is deleted afterwards. Only with `open_in_mailcraft` does it start the MailCraft desktop app, to open files there; it never drives the app and opens no network socket.
- It **reads only the files you name** (absolute paths) and **writes new files only where you ask**, never overwriting an existing file unless you set `overwrite: true`.
- It makes **no network requests**, sends no telemetry and stores no data. Its environment variables are only the settings above (`MAILCRAFT_DIR`, `MAILCRAFT_CLI`).
- It installs nothing and runs no package manager: everything it needs is in this folder.

## Install

In Claude Code:

```
/plugin marketplace add jhonsu01/sunsam-plugins
/plugin install mailcraft-bridge@sunsam-plugins
```

The same connector is also available as a Claude Desktop extension (`.mcpb`), for Codex and DeepSeek Harness, and in the Sunsam Code marketplace: see [jhonsu01/mailcraft-mcp-server](https://github.com/jhonsu01/mailcraft-mcp-server).

## Support

Issues and questions: [https://github.com/jhonsu01/mailcraft-mcp-server/issues](https://github.com/jhonsu01/mailcraft-mcp-server/issues). Privacy: [PRIVACY.md](https://github.com/jhonsu01/sunsam-plugins/blob/main/PRIVACY.md).

## License

Apache-2.0. MailCraft is an open-source project by Storytold (MIT or Apache-2.0). This plugin is a community project by Jhon Supelano; it is not affiliated with or endorsed by MailCraft, Storytold or Anthropic.
