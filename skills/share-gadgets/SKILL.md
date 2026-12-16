---
name: share-gadgets
description: Put Gadget Flow products, a comparison or a blog guide into a short list with Gadget Flow links that someone can copy and share with another person. Use when someone asks to share, send, forward or save gadget picks, a gift list, or a comparison from Gadget Flow.
---

# Share Gadget Flow picks

Use the Gadget Flow MCP server (`https://thegadgetflow.com/mcp`). The server has no tool that sends messages or email, and this skill does not send anything. It prepares text with links that the person can copy and share themselves.

## Steps

1. **Collect the picks.** Use the products or articles already found in the conversation. If none are there yet, find them first with `gfl-mcp-search-products` or `gfl-mcp-filter-products` (products) or `gfl-mcp-search-articles` (guides), as the `find-gadgets` skill describes.
2. **Check details if needed.** If a price or key spec is unclear, read the product with `gfl-mcp-get-content` (`id`).
3. **Write a shareable list.** Keep it short and easy to paste into a message:
   - A one-line heading, for example "Gift ideas for a coffee lover, under 100 USD".
   - One line per product: title, USD price if listed, one short detail from the tool result, and the Gadget Flow `url` exactly as returned (keep its tracking parameters).
   - For a comparison, a compact table or one line per product with the specs that differ, plus each product's link.
   - For a guide, the article title and its Gadget Flow `url`.
4. **Say it is ready to copy.** Tell the person they can copy the list and share it however they like. Do not offer to send it by email or message, and do not claim it was sent.

## Notes

- Use only titles, prices, details and links the tools returned.
- Mention caveats the tools return, such as pre-order or crowdfunding.
- Links open the Gadget Flow page, not a store checkout.
