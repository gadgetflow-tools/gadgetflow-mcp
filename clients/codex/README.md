# Codex CLI

Official source: https://developers.openai.com/codex/mcp (retrieved 23 Nov 2026).

Streamable HTTP servers are configured with a `[mcp_servers.<name>]` table and a required `url` in `~/.codex/config.toml` or project `.codex/config.toml` (trusted projects only).

```toml
[mcp_servers.gadgetflow]
url = "https://thegadgetflow.com/mcp"
```

CLI:

```bash
codex mcp add gadgetflow --url https://thegadgetflow.com/mcp
```

No authentication fields are needed for this public server.
