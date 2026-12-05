"""Build the Claude Code plugin folders of the Craft Bridges from their published releases.

For every Craft connector listed in the Sunsam Code marketplace (marketplace.json), this script downloads the
released .mcpb, checks its SHA-256 against the marketplace, and writes plugins/<app>-bridge/ with:
  .claude-plugin/plugin.json   name, metadata, userConfig and the local MCP server (node dist/bundle.cjs)
  dist/bundle.cjs              the connector, exactly as released (readable, not minified)
  README.md, LICENSE, assets/icon.png (and assets/screenshot.png when present in screenshots/)
and the root .claude-plugin/marketplace.json, so the repository is also a Claude Code marketplace.

Usage: python scripts/build.py            (rebuild; fails if a release is not in releases.lock.json)
       python scripts/build.py --accept   (after a connector release: review it, then record its SHA-256 in the lock)

The SHA-256 of every accepted .mcpb is pinned in releases.lock.json, committed here: the marketplace that supplies the
download URLs cannot also vouch for what they download. Listing metadata is checked too (author fixed in this script,
links only to github.com/jhonsu01).
"""
import hashlib, io, json, os, re, shutil, sys, urllib.request, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKETPLACE = 'https://raw.githubusercontent.com/jhonsu01/marketplace-SunsamCode/main/marketplace.json'
REPO = 'https://github.com/jhonsu01/sunsam-plugins'
CRAFT = ['designcraft', 'effectcraft', 'lightcraft', 'photocraft', 'vectorcraft', 'filmcraft', 'pdfcraft', 'wordcraft', 'soundcraft', 'deckcraft', 'gridcraft',
         'figcraft', 'anicraft', 'texturecraft', 'materialcraft', 'mailcraft', 'parametric-cad']
# The app each connector drives, when it is not the Storytold app named like the connector:
# (app name, GitHub repository, owner, note shown with the licence)
ORIGIN = {
    'mailcraft': ('MailCraft', 'UCSLabs/mailcraft', 'UCS Labs', ''),
    'parametric-cad': ('SolidCraft', 'tangency-labs/solidcraft', 'Tangency Labs',
                       ' The SolidCraft name is used only to say which app this plugin works with; the plugin does not use the SolidCraft logo or icon.'),
}
# Connectors that drive their app through its loopback control channel (open_in_<app> control=true): the only socket
# a server opens. Reviewed here; a release whose manifest disagrees (a control_port setting gained or lost) stops the
# build until this list is changed on purpose. The others open no socket at all.
CONTROL = {'designcraft', 'effectcraft', 'lightcraft', 'photocraft', 'vectorcraft', 'filmcraft', 'wordcraft', 'soundcraft', 'deckcraft', 'gridcraft'}
LOCK = os.path.join(ROOT, 'releases.lock.json')
AUTHOR = {'name': 'Jhon Supelano', 'url': 'https://github.com/jhonsu01'}
OUR_REPO = re.compile(r'^https://github\.com/jhonsu01/[A-Za-z0-9._-]+$')
SAFE_NAME = re.compile(r'^[A-Za-z0-9 ._-]{1,40}$')
USER_CONFIG_KEYS = {'type', 'title', 'description', 'required', 'default', 'sensitive', 'min', 'max'}


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'sunsam-plugins-build'})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()


def has_control(app, m):
    declared = 'control_port' in (m.get('user_config') or {})
    if declared != (app in CONTROL):
        sys.exit(f'{app}: the release {"has" if declared else "has no"} control_port setting but CONTROL says otherwise. '
                 'Review the change, then update CONTROL in scripts/build.py.')
    return declared


def readme(app, m, c, has_shot, control):
    App, origin, owner, note = ORIGIN.get(app, (m['display_name'].replace(' Bridge', ''), f'storytold/{app}', 'Storytold', ''))
    cli, tool = f'{App.lower()}-cli', App.lower()
    env = m['server']['mcp_config'].get('env', {})
    tools = '\n'.join(f"| `{t['name']}` | {t['description']} |" for t in m.get('tools', []))
    config = '\n'.join(f"| `{k}` | {v['title']} | {v['description']} |" for k, v in m.get('user_config', {}).items())
    long = m['long_description'].split('\n\nThe connector drives')[0]
    control = (f'Only with `open_in_{tool}` does it start the {App} desktop app, to open files there; it never drives the app and opens no network socket.'
               if not control else
               f'Only with `open_in_{tool}` does it start the {App} desktop app; with `control=true` that app listens on a loopback-only port on your own machine (`127.0.0.1`).')
    shot = f"\n![{m['display_name']}: example result](assets/screenshot.png)\n" if has_shot else ''
    return f"""# {m['display_name']}

{m['description']}
{shot}
{long}

## Requirements

- **{App}** installed on Windows, macOS or Linux, with its command-line engine `{cli}` ([{App} releases](https://github.com/{origin}/releases); on macOS also the separate `{cli}` zip). The plugin finds it in the standard install folders or on `PATH`; otherwise set its folder in the plugin settings.
- **Node.js 20 or later** on `PATH` (the plugin's MCP server runs with `node`).
- Claude Code or another Claude app that runs local MCP servers from plugins.

## Tools

| Tool | What it does |
| --- | --- |
{tools}

## Settings

All settings are optional; leave them empty to auto-detect.

| Setting | Title | Meaning |
| --- | --- | --- |
{config}

## What this plugin runs, reads and sends

- It starts one **local MCP server**: `node ${{CLAUDE_PLUGIN_ROOT}}/dist/bundle.cjs`. `dist/bundle.cjs` is the readable, unminified build of [{c['repository'].split('github.com/')[1]}]({c['repository']}) version {m['version']} (source code, tests and changelog are in that repository).
- The server runs the **{App} engine installed on your computer** (`{cli}`) as a child process, one private engine per job in a temporary folder that is deleted afterwards. {control}
- It **reads only the files you name** (absolute paths) and **writes new files only where you ask**, never overwriting an existing file unless you set `overwrite: true`.
- It makes **no network requests**, sends no telemetry and stores no data. Its environment variables are only the settings above ({', '.join(f'`{k}`' for k in env)}).
- It installs nothing and runs no package manager: everything it needs is in this folder.

## Install

In Claude Code:

```
/plugin marketplace add jhonsu01/sunsam-plugins
/plugin install {app}-bridge@sunsam-plugins
```

The same connector is also available as a Claude Desktop extension (`.mcpb`), for Codex and DeepSeek Harness, and in the Sunsam Code marketplace: see [{c['repository'].split('github.com/')[1]}]({c['repository']}).

## Support

Issues and questions: [{c['repository']}/issues]({c['repository']}/issues). Privacy: [PRIVACY.md]({REPO}/blob/main/PRIVACY.md).

## License

{m['license']}. {App} is an open-source project by {owner} (MIT or Apache-2.0). This plugin is a community project by {AUTHOR['name']}; it is not affiliated with or endorsed by {App}, {owner} or Anthropic.{note}
"""


def checked_repo(app, url):
    if not OUR_REPO.match(url or ''):
        sys.exit(f'{app}: repository {url!r} is not a https://github.com/jhonsu01/<repo> URL')
    return url


def main():
    accept = '--accept' in sys.argv[1:]
    lock = json.load(open(LOCK, encoding='utf-8')) if os.path.exists(LOCK) else {}
    market = json.loads(fetch(MARKETPLACE))
    conns = {c['name'].replace('-mcp-server', ''): c for c in market['connectors']}
    entries = []
    for app in CRAFT:
        c = conns[app]
        blob = fetch(c['mcpb']['url'])
        digest = hashlib.sha256(blob).hexdigest()
        if digest != c['mcpb']['sha256']:
            sys.exit(f'{app}: SHA-256 mismatch ({digest} != {c["mcpb"]["sha256"]})')
        pinned = lock.get(app, {})
        if pinned.get('sha256') != digest:
            if not accept:
                sys.exit(f'{app}: {c["mcpb"]["url"]} ({digest}) is not the release pinned in releases.lock.json '
                         f'({pinned.get("version")} {pinned.get("sha256")}). Review it, then run with --accept.')
            lock[app] = {'version': c['version'], 'url': c['mcpb']['url'], 'sha256': digest}
            print(f'{app}: accepted {c["version"]} {digest}')
        z = zipfile.ZipFile(io.BytesIO(blob))
        m = json.loads(z.read('manifest.json'))
        repo = checked_repo(app, c['repository'])
        if not SAFE_NAME.match(m['display_name']):
            sys.exit(f'{app}: unexpected display name {m["display_name"]!r}')
        control = has_control(app, m)  # before anything is written: a drift stops the build with the folders intact
        name = f'{app}-bridge'
        out = os.path.join(ROOT, 'plugins', name)
        shutil.rmtree(out, ignore_errors=True)
        os.makedirs(os.path.join(out, '.claude-plugin'))
        os.makedirs(os.path.join(out, 'dist'))
        os.makedirs(os.path.join(out, 'assets'))
        open(os.path.join(out, 'dist', 'bundle.cjs'), 'wb').write(z.read('dist/bundle.cjs'))
        open(os.path.join(out, 'LICENSE'), 'wb').write(z.read('LICENSE'))
        open(os.path.join(out, 'assets', 'icon.png'), 'wb').write(z.read('icon.png'))
        shot = os.path.join(ROOT, 'screenshots', f'{app}.png')
        has_shot = os.path.exists(shot)
        if has_shot:
            shutil.copyfile(shot, os.path.join(out, 'assets', 'screenshot.png'))
        server = app
        env = {k: re.sub(r'\$\{user_config\.(\w+)\}', r'${user_config.\1}', v) for k, v in m['server']['mcp_config'].get('env', {}).items()}
        plugin = {
            'name': name,
            'displayName': m['display_name'],
            'version': m['version'],
            'description': m['description'],
            'author': AUTHOR,
            'homepage': repo,
            'repository': REPO,
            'license': m['license'],
            'keywords': [k for k in m.get('keywords', []) if re.fullmatch(r'[a-z0-9-]+', k)][:12],
            'icon': './assets/icon.png',
            'documentationUrl': repo + '#readme',
            'supportUrl': repo + '/issues',
            'privacyPolicyUrl': REPO + '/blob/main/PRIVACY.md',
            # every option gets a default: Cowork ignores a server whose ${user_config.*} option has none (it never prompts);
            # an empty value means "auto-detect" to the server
            'userConfig': {k: {**{kk: vv for kk, vv in v.items() if kk in USER_CONFIG_KEYS}, 'default': v.get('default', '')} for k, v in m.get('user_config', {}).items()},
            'mcpServers': {server: {'command': 'node', 'args': ['${CLAUDE_PLUGIN_ROOT}/dist/bundle.cjs'], 'env': env}},
            # the only socket a server opens: the app's optional control channel on this computer (open_in_<app> control=true)
            'network': {'hosts': ['127.0.0.1'] if control else []},
        }
        with open(os.path.join(out, '.claude-plugin', 'plugin.json'), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(plugin, f, indent=2, ensure_ascii=False)
            f.write('\n')
        with open(os.path.join(out, 'README.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(readme(app, m, c, has_shot, control))
        # display fields on the entry too: users see them in the listing before installing
        entries.append({
            'name': name,
            'displayName': plugin['displayName'],
            'source': f'./plugins/{name}',
            'description': m['description'],
            'version': m['version'],
            'author': plugin['author'],
            'homepage': plugin['homepage'],
            'repository': REPO,
            'license': plugin['license'],
            'keywords': plugin['keywords'],
            'category': (c.get('category') or 'productivity').lower(),
        })
        print(f'{name} {m["version"]} ok')
    mk = {
        'name': 'sunsam-plugins',
        'owner': {'name': 'Jhon Supelano', 'url': 'https://github.com/jhonsu01'},
        'metadata': {'description': 'Craft Bridges: community Claude Code plugins that connect Claude to the open-source Craft apps installed on your computer.', 'version': '1.0.0'},
        'plugins': entries,
    }
    if accept:
        with open(LOCK, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(dict(sorted(lock.items())), f, indent=2)
            f.write('\n')
    os.makedirs(os.path.join(ROOT, '.claude-plugin'), exist_ok=True)
    with open(os.path.join(ROOT, '.claude-plugin', 'marketplace.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(mk, f, indent=2, ensure_ascii=False)
        f.write('\n')


if __name__ == '__main__':
    main()
