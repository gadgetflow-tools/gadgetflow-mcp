# Gemini CLI extension and settings

Official sources (retrieved 23 Nov 2026):

- Extension format: https://geminicli.com/docs/extensions/reference/
- MCP servers: https://google-gemini.github.io/gemini-cli/docs/tools/mcp-server.html

`gemini-extension.json` in this folder uses `httpUrl` for the Streamable HTTP endpoint — that is the documented property name on the MCP server page (`httpUrl` → Streamable HTTP; bare `url` → SSE).

Add without installing the extension:

```bash
gemini mcp add --transport http gadgetflow https://thegadgetflow.com/mcp
```

Install this extension from a **local path** (verified documented method):

```bash
gemini extensions install /path/to/gadgetflow-mcp/clients/gemini
```

Official `gemini extensions install` docs describe a **GitHub repository URL** or a local path. A Bitbucket git URL is not documented. After cloning this repository, install from the local `clients/gemini` path above.

The extension directory name should match `"name": "gadgetflow"`.
