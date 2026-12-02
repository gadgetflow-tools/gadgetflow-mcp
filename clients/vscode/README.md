# VS Code / GitHub Copilot — MCP snippet and install link

Official handler (VS Code docs, `vscode-docs` api/extension-guides/ai/mcp.md, dated 18 Nov 2026 in the source we retrieved):

```
vscode:mcp/install?{json-configuration}
```

The JSON is URL-encoded (not base64). The server `name` lives **inside** the JSON, with `type` and `url` for a remote server.

- **Snippet for `mcp.json`:** `mcp.json` in this folder. VS Code uses a top-level `servers` map with `type: "http"`.
- **Install-handler JSON:** `install-config.json`
- **Deeplink:** `vscode:mcp/install?%7B%22name%22%3A%22gadgetflow%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fthegadgetflow.com%2Fmcp%22%7D`
- **HTTPS redirect** for READMEs: `https://vscode.dev/redirect/mcp/install?name=gadgetflow&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fthegadgetflow.com%2Fmcp%22%7D`
- Insiders: the same JSON with the `vscode-insiders:` scheme, or add `&quality=insiders` on the vscode.dev redirect.

CLI equivalent documented by VS Code:  
`code --add-mcp '{"name":"gadgetflow","type":"http","url":"https://thegadgetflow.com/mcp"}'`
