# Cursor — MCP snippet, deeplink, and plugin

Official install-link format (https://cursor.com/docs/mcp/install-links, retrieved 23 Nov 2026):

```
cursor://anysphere.cursor-deeplink/mcp/install?name=$NAME&config=$BASE64_ENCODED_CONFIG
```

`name` is the mcp.json key. `config` is the JSON **value** for that key, JSON-stringified then base64-encoded. For this remote server the config is `{"url":"https://thegadgetflow.com/mcp"}`.

- **mcp.json snippet:** `mcp.json` in this folder (also at the repo root).
- **Deeplink:** `cursor://anysphere.cursor-deeplink/mcp/install?name=gadgetflow&config=eyJ1cmwiOiJodHRwczovL3RoZWdhZGdldGZsb3cuY29tL21jcCJ9`
- **HTTPS installer** (safer in a README, because some hosts strip `cursor://`): `https://cursor.com/install-mcp?name=gadgetflow&config=eyJ1cmwiOiJodHRwczovL3RoZWdhZGdldGZsb3cuY29tL21jcCJ9`

Decoded config (base64 `eyJ1cmwiOiJodHRwczovL3RoZWdhZGdldGZsb3cuY29tL21jcCJ9`):

```json
{
  "url": "https://thegadgetflow.com/mcp"
}
```

## Cursor plugin

Cursor loads plugins as:

- Agent Plugins: `plugin.json` at the plugin root, plus `mcp.json` at the root (this repo has both).
- Cursor Plugins: `.cursor-plugin/plugin.json` (also present).

The official submit path for the **first-party Cursor Marketplace** is a public Git repository at https://cursor.com/marketplace/publish, with manual review, and "all plugins must be open source." The docs say "Git repository," not "GitHub only." Whether that form accepts a Bitbucket URL is not documented.

**cursor.directory** is a separate community listing. Its submit page (https://cursor.directory/plugins/new?type=mcp_server) says "Auto-detect from a GitHub repo or create one manually." The GitHub auto-detect path is GitHub-only; the manual path may not require GitHub.
