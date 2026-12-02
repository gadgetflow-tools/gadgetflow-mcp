# Claude.ai — add the Gadget Flow server as a custom connector

Official directory-adjacent wording (Glama FAQ quotes the same product path; Anthropic's submission docs tell authors to test by adding the server as a custom connector and calling each tool): in Claude, open **Customize → Connectors** (also documented as [claude.ai/customize/connectors](https://claude.ai/customize/connectors)) and add a custom connector.

The Gadget Flow Team connector on claude.ai already works with all 7 tools. Claude.ai custom connectors connect from Anthropic's servers, not from the browser.

Use https://thegadgetflow.com/mcp, which is live in production as of 25 November 2026 (Asia/Yerevan).

1. Open https://claude.ai/customize/connectors (Team/Enterprise: only admins can add servers, per Claude Code docs).
2. Add a custom connector.
3. Name: `Gadget Flow`.
4. URL: `https://thegadgetflow.com/mcp`
5. Authentication: none (public data). Official connector auth guidance: "OAuth 2.0 if your tools act on a user's account, or no authentication for public data."
6. Save, start a new conversation, enable the connector, and try: "Gift for a coffee lover, under $100" and "Check the Gadget Flow server info."

## Sign-in message

A message "Couldn't register with … sign-in service" sometimes appears. It is only cosmetic, and the connector works after a page refresh.

## Directory listing (separate)

To list the connector publicly, use the developer portal at https://claude.ai/directory/manage (paid Claude plan). The directory no longer accepts local desktop-extension submissions.
