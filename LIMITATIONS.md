# Honest limitations of the public MCP server

The published server URL is https://thegadgetflow.com/mcp, live in production as of 25 November 2026 (Asia/Yerevan).

## What works

- The server is public, needs no login, and speaks Streamable HTTP at  
  https://thegadgetflow.com/mcp
- `serverInfo` is `GadgetFlow (public)` v0.6.1 (checked 16 December 2026, Asia/Yerevan).
- All tools are annotated `readOnlyHint: true`: seven for every client, plus `gfl-mcp-show-products` for clients that support MCP app UI (checked 16 December 2026, Asia/Yerevan).
- Simple shopper questions are answered.
- USD prices in tool results have matched the live product pages where they were checked.
- Claude.ai and ChatGPT custom connectors connect from Anthropic's and OpenAI's servers. The Gadget Flow Team connector on claude.ai already works with all 7 tools.

## What does not work, or is incomplete

1. **No buy links in tool results.** Agents get the Gadget Flow product URL, not the retailer checkout or "buy" URL.
2. **Availability is often empty or inconsistent.**
3. **Brand is often missing,** including on some newer products.
4. **Spec labels are not consistent enough for reliable comparisons** in some cases.
5. **Partial on-site discovery files.** `/llms.txt` is live (since 1 December 2026, Asia/Yerevan) and describes the MCP server. `/.well-known/mcp` and related `/.well-known/mcp*` paths still returned 404 on 2 December 2026.
6. **Usage is logged on the server** (counters and an audit log in WP Admin). Result links are not yet UTM-tagged.
7. **Custom connector sign-in message.** A message "Couldn't register with … sign-in service" sometimes appears. It is only cosmetic, and the connector works after a page refresh.
8. **Prompts and resources** were advertised but empty when the protocol was probed.
9. **ChatGPT Deep Research / company knowledge** expect tools literally named `search` and `fetch`. This server does not provide those names. Developer Mode custom connectors can still use the seven existing tools.

## Buy links

Product results include the Gadget Flow product page URL, not a retailer checkout URL. Agents can link shoppers to Gadget Flow product pages, but they cannot send a shopper directly to a store.
