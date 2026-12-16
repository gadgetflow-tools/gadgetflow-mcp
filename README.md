# Gadget Flow public MCP server — client plugins

**Plugin package version:** 1.0.0 (independent of the live server's `serverInfo` version).

This repository packages the Gadget Flow public MCP server so AI clients can connect to it. The Claude plugin in this repository also includes skills that show Claude how to use the server to find, filter, compare and share gadgets and gift ideas.

- **Server URL:** https://thegadgetflow.com/mcp
- **Legacy alias:** the older address `https://thegadgetflow.com/wp-json/gfl-mcp/v1/public` still works. Every published link — config snippets, install links, `server.json`, and the `claude mcp add` command — uses `/mcp`.
- **Transport:** Streamable HTTP (MCP protocol `2025-11-25`, verified against the live server on 2 December 2026, Asia/Yerevan). Clients must send the `Mcp-Session-Id` returned by `initialize` on later requests.
- **serverInfo:** `GadgetFlow (public)` v0.6.1 (checked 16 December 2026, Asia/Yerevan)
- **Instructions from the server:** "Find gadgets, browse categories and read the Gadget Flow blog."
- **Auth:** none. All tools are read-only (`readOnlyHint: true`): seven for every client, plus `gfl-mcp-show-products` for clients that can show product cards.
- **Repository:** https://github.com/gadgetflow-tools/gadgetflow-mcp
- **Issues and contributions:** use GitHub. [Bitbucket](https://bitbucket.org/thegadgetflow/gadgetflow-mcp) is a read-only mirror.

Official registry namespace (domain-based): **`com.thegadgetflow/public`**. Publishing that name requires proving control of `thegadgetflow.com` with DNS or HTTP authentication. See [registry/mcp-registry-auth.example.txt](registry/mcp-registry-auth.example.txt) for the HTTP proof file format.

## Limitations (read before installing)

- **No retailer buy links.** Product results include the Gadget Flow product page URL only. Agents can link shoppers to the Gadget Flow product page but cannot send a shopper to a purchase URL.
- **Availability is often empty or inconsistent.**
- **Brand is often missing,** including on some newer products.
- **Discovery files:** `/llms.txt` is live (published 1 December 2026, Asia/Yerevan) and describes the MCP server. `/.well-known/mcp` and the other `/.well-known/mcp*` paths still returned 404 on 2 December 2026. `robots.txt` did not mention the MCP server when last checked.
- **Usage is logged on the server** (counters and an audit log in WP Admin). Result links are not yet UTM-tagged.
- **Custom connector sign-in message.** A message "Couldn't register with … sign-in service" sometimes appears. It is only cosmetic, and the connector works after a page refresh. Claude.ai and ChatGPT custom connectors connect from Anthropic's and OpenAI's servers. The Gadget Flow Team connector on claude.ai already works with all 7 tools.

A fuller note is in [LIMITATIONS.md](LIMITATIONS.md).

## One-click and copy-paste install

https://thegadgetflow.com/mcp is live in production as of 25 November 2026 (Asia/Yerevan).

### Cursor

Copy this into `~/.cursor/mcp.json` (user) or the project `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "gadgetflow": {
      "url": "https://thegadgetflow.com/mcp"
    }
  }
}
```

Add to Cursor (app deeplink). Some README hosts strip `cursor://` hrefs, so the https installer is also provided:

- Deeplink: `cursor://anysphere.cursor-deeplink/mcp/install?name=gadgetflow&config=eyJ1cmwiOiJodHRwczovL3RoZWdhZGdldGZsb3cuY29tL21jcCJ9`
- HTTPS installer: `https://cursor.com/install-mcp?name=gadgetflow&config=eyJ1cmwiOiJodHRwczovL3RoZWdhZGdldGZsb3cuY29tL21jcCJ9`

Details: [clients/cursor/README.md](clients/cursor/README.md).

### VS Code

```json
{
  "servers": {
    "gadgetflow": {
      "type": "http",
      "url": "https://thegadgetflow.com/mcp"
    }
  }
}
```

- Install link: `vscode:mcp/install?%7B%22name%22%3A%22gadgetflow%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fthegadgetflow.com%2Fmcp%22%7D`
- HTTPS redirect (for READMEs): `https://vscode.dev/redirect/mcp/install?name=gadgetflow&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fthegadgetflow.com%2Fmcp%22%7D`

Details: [clients/vscode/README.md](clients/vscode/README.md).

### Claude Code

Add a remote server (no git repo required):

```bash
claude mcp add --transport http gadgetflow https://thegadgetflow.com/mcp
```

Or use the plugin from this public GitHub repository. Official Claude Code docs (Host and maintain a marketplace, retrieved 23 Nov 2026) say to give users the **full git URL**, not a shorthand:

```text
/plugin marketplace add https://github.com/gadgetflow-tools/gadgetflow-mcp.git
/plugin install gadgetflow@gadgetflow
```

Plugin files: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.mcp.json`, and the skills in `skills/`.

### Claude plugin (directory listing, draft)

The plugin bundles the Gadget Flow connector (`https://thegadgetflow.com/mcp`, the same server as the Gadget Flow connector in the Claude directory) with four skills:

| Skill | What it does |
| --- | --- |
| `find-gadgets` | Finds gadgets and gift ideas, reads product pages, and finds blog guides and gift lists. |
| `filter-gadgets` | Narrows products by budget and currency, category, brand, collection, use case, must-have features, availability, or current discount. |
| `compare-gadgets` | Lines up 2 to 5 products side by side on price, availability, brand, site score and specs. |
| `share-gadgets` | Writes a short list of picks with Gadget Flow links that the person can copy and share. It sends nothing. |

The plugin runs no code of its own. It only gives Claude instructions (the skills) and the address of the public, read-only Gadget Flow MCP server. Requests Claude makes through that server go to thegadgetflow.com, where usage is logged, as described under Limitations.

### Claude Desktop

Claude Desktop picks up connectors from the signed-in claude.ai account. Add the server as a custom connector on claude.ai (see [clients/claude-ai/INSTRUCTIONS.md](clients/claude-ai/INSTRUCTIONS.md)), and it is available in Claude Desktop for that account. This package does not include a local Desktop extension bundle. Details: [claude-desktop/README.md](claude-desktop/README.md).

### Claude.ai custom connector

Paid-plan UI steps are in [clients/claude-ai/INSTRUCTIONS.md](clients/claude-ai/INSTRUCTIONS.md). The Gadget Flow Team connector on claude.ai already works with all 7 tools. The Connectors Directory is a separate, reviewed listing.

### ChatGPT (Developer Mode / custom connector)

UI steps: [clients/chatgpt/INSTRUCTIONS.md](clients/chatgpt/INSTRUCTIONS.md). Developer Mode custom connectors do **not** require tools named `search` and `fetch`. Those exact names **are** required for ChatGPT Deep Research and company knowledge. This server does not expose tools with those names. See the gap note in that file.

### Windsurf / Devin

Official current config (Devin / Windsurf docs, retrieved 23 Nov 2026) uses `~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows) or project `.devin/mcp_config.json`:

```json
{
  "mcpServers": {
    "gadgetflow": {
      "url": "https://thegadgetflow.com/mcp"
    }
  }
}
```

Windsurf Cascade docs also accept `serverUrl` for the same remote HTTP case. Snippets: [clients/windsurf-devin/](clients/windsurf-devin/).

### Gemini CLI

Add a remote server:

```bash
gemini mcp add --transport http gadgetflow https://thegadgetflow.com/mcp
```

Or install the extension from a local checkout (`gemini-extension.json` uses the official `httpUrl` field). Official extension-install docs describe a GitHub repository URL or a local path. After cloning this repository, run `gemini extensions install /path/to/gadgetflow-mcp/clients/gemini`. Files: [clients/gemini/](clients/gemini/).

### Codex CLI

```bash
codex mcp add gadgetflow --url https://thegadgetflow.com/mcp
```

Or add the table in [clients/codex/config.txt](clients/codex/config.txt) to `~/.codex/config.toml`.

## Tools (verified from tools/list on 16 December 2026, Asia/Yerevan)

| Tool | Title | What it does |
| --- | --- | --- |
| `gfl-mcp-server-info` | Server info | Health check; lists tools. No input. |
| `gfl-mcp-search-products` | Search products | Search or list products; filters for category, use case, collection, brand, price (USD, EUR, CAD or GBP), availability and current discount. |
| `gfl-mcp-filter-products` | Filter products | Matches up to 10 products to a shopper's request in plain words, with an optional budget, categories, use cases and must-have features. |
| `gfl-mcp-compare-products` | Compare products | Side-by-side specs for 2 to 5 product ids. |
| `gfl-mcp-get-content` | Get content | Full product or article by id or Gadget Flow URL. |
| `gfl-mcp-search-articles` | Search articles | Blog guides, reviews, and gift lists. |
| `gfl-mcp-get-taxonomy` | Get taxonomy | Lists `category`, `use_case`, `collection`, `blog_category`, or `brand` slugs. |
| `gfl-mcp-show-products` | Show products | Shows products as cards in the chat. Listed only for clients that support MCP app UI. |

## Example prompts

- Gift for a coffee lover, under $100
- Find wireless earbuds under $50
- Compare these two products (after a search, using the ids returned)
- What is in the "home office" use case?
- Find a recent gift guide on the blog

## Verify the live server

From a checkout of this repository:

```bash
python3 tests/connect_remote.txt
```

The script checks the live server and reports its `serverInfo` and tools. It was written when the server reported v0.2.2 with seven tools; on 16 December 2026 the server reported v0.6.1.

## Licence

This repository is licensed under the MIT License. See [LICENSE](LICENSE).

## Contact

- Website: https://thegadgetflow.com
- Support: support@thegadgetflow.com
- Privacy: https://thegadgetflow.com/privacy-policy/
- Terms: https://thegadgetflow.com/terms-of-use/
