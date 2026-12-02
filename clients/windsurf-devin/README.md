# Windsurf / Devin — MCP config

Two official pages were retrieved on 23 Nov 2026, and they do not use identical field names. Both are included.

## Devin CLI / current Devin config files

Source: https://docs.devin.ai/cli/extensibility/mcp/configuration

From Devin v3000.3, MCP servers live in:

- User: `~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows)
- Project: `.devin/mcp_config.json`
- Local override: `.devin/mcp_config.local.json`

Remote servers use `url` (Streamable HTTP by default):

```json
{
  "mcpServers": {
    "gadgetflow": {
      "url": "https://thegadgetflow.com/mcp"
    }
  }
}
```

See `mcp_config.json`. CLI: `devin mcp add gadgetflow --url https://thegadgetflow.com/mcp`

## Windsurf Cascade

Source: https://docs.devin.ai/windsurf/plugins/cascade/mcp

Cascade's "Open MCP config file" action opens the Cortex-managed file, documented as `~/.config/devin/mcp_config.json`. For remote HTTP, that page says the config "requires a `serverUrl` or `url` field" and shows a `serverUrl` example. See `mcp_config.cascade.json`.

The same page notes a separate editor discovery file still at `~/.codeium/windsurf/mcp_config.json` (or `windsurf-next`). Prefer the file Cascade actually opens.
