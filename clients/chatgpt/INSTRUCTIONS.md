# ChatGPT — add the Gadget Flow MCP server as a custom connector

Official source: [Add custom MCP server](https://developers.openai.com/api/docs/guides/custom-mcp-server) (retrieved 23 Nov 2026). Follow these steps in the ChatGPT UI.

Use https://thegadgetflow.com/mcp, which is live in production as of 25 November 2026 (Asia/Yerevan). ChatGPT custom connectors connect from OpenAI's servers, not from the browser.

A message "Couldn't register with … sign-in service" sometimes appears. It is only cosmetic, and the connector works after a page refresh.

## Developer Mode / custom connector (uses the seven existing tools)

Official docs: use ChatGPT on the web. Workspace permissions apply.

1. Go to **ChatGPT Plugins**.
2. Select the plus button, then **Add custom MCP server**.
3. Name: `Gadget Flow`. Optional description: `Find the right gadget or gift fast. Filter by budget, category or brand, compare picks and share them.`
4. Connection — Server URL: `https://thegadgetflow.com/mcp`
5. Authentication: **No authentication**.
6. Review the risk warning, select **I understand and want to continue**, then **Create as a plugin**.
7. Install the resulting plugin, then in a new chat type `@` and choose **Gadget Flow**.

Supported transports in that doc: SSE and streaming HTTP. This server is Streamable HTTP.

OpenAI's official text for this path: "Custom MCP servers do not require `search`/`fetch` tools. Any tools your app exposes … are available, subject to confirmation settings."

All seven Gadget Flow tools are annotated `readOnlyHint: true`.

If the UI in a given plan is labelled **Settings → Developer Mode** (that wording appears in later Help/community notes), use the screen that actually offers "Add custom MCP server" on that account, and still paste the same URL.

## Gap: Deep Research and company knowledge need `search` and `fetch`

Official source: [Building MCP servers for plugins and API integrations](https://developers.openai.com/api/docs/mcp) (retrieved 23 Nov 2026).

To work with ChatGPT Deep Research and company knowledge, a server should implement two read-only tools **named exactly** `search` and `fetch`, with the documented result shapes (`results[].id/title/url` and a fetch document with `id`, `title`, `text`, `url`, optional `metadata`).

This live server does **not** expose tools with those names. Its closest tools are `gfl-mcp-search-products`, `gfl-mcp-search-articles`, and `gfl-mcp-get-content`. Deep Research and company knowledge are therefore unsupported unless the live server later adds tools with those exact names.

## Public OpenAI plugin / apps directory

That is a different path from a personal custom connector. It needs a verified developer identity, a plugin ZIP, and review.
