---
name: find-gadgets
description: Find gadgets, products or gift ideas on Gadget Flow, or read a Gadget Flow product page, review or blog guide. Use when someone asks to find a gadget or gift, asks what Gadget Flow has, asks about a product on thegadgetflow.com, or says they have the Gadget Flow plugin or connector.
---

# Find gadgets on Gadget Flow

Use the Gadget Flow MCP server (`https://thegadgetflow.com/mcp`). All of its tools are read-only and need no sign-in. Tool names in the tool list start with `gfl-mcp-`. Never call a tool that is not in the current tool list, and never invent product ids, prices, specs or links: use only what the tools return.

## Tools used here

| Tool | Use it for | Main inputs |
| --- | --- | --- |
| `gfl-mcp-search-products` | Find products by text, or list them by newest or price | `query`, `category`, `use_case`, `collection`, `brand` (slugs), `price_min`, `price_max`, `currency` (USD, EUR, CAD, GBP), `available_only`, `on_sale`, `sort` (relevance, newest, price_asc, price_desc), `limit` (1 to 20), `cursor` |
| `gfl-mcp-filter-products` | Match a shopper's request written in plain words, with a budget and must-haves | `intent` (required), `budget_min`, `budget_max`, `currency`, `categories`, `use_cases`, `constraints`, `available_only`, `on_sale`, `limit` (1 to 10) |
| `gfl-mcp-get-taxonomy` | Look up slugs before filtering | `taxonomy` (required: category, use_case, collection, blog_category, brand), `parent`, `limit`, `cursor` |
| `gfl-mcp-get-content` | Read one product or article in full | `id` or `url` (not both), `part` for long texts |
| `gfl-mcp-search-articles` | Find blog guides, reviews and gift lists | `query`, `blog_category`, `sort` (relevance, newest), `limit` (1 to 20), `cursor` |
| `gfl-mcp-show-products` | Show results as product cards, only when this tool is in the tool list | `ids`, `title`, `source`, `notice` |

## Steps

1. **Understand the request.** Note the product type, who it is for, any budget and currency, and any must-haves (for example waterproof or USB-C).
2. **Pick the tool.**
   - A named product, a product type, a brand, or "what's new": use `gfl-mcp-search-products`.
   - A request in the shopper's own words, such as "a gift for a coffee lover under 100 dollars" or "something for my home office": use `gfl-mcp-filter-products` with `intent` set to that request.
   - If the shopper narrows results by budget, category, brand, use case or must-haves, follow the `filter-gadgets` skill.
3. **Use slugs, not guesses.** Category, use case, collection and brand filters take slugs. If you are not sure of a slug, call `gfl-mcp-get-taxonomy` for that taxonomy first and use a slug it returns.
4. **Read details when needed.** To answer a question about one product's specs or description, call `gfl-mcp-get-content` with its `id` or Gadget Flow `url`. If the text has more than one part (`next_part`), ask for the next `part`.
5. **Use the blog for guides.** For "best", "top", gift guide or review questions, `gfl-mcp-search-articles` finds Gadget Flow guides and gift lists. Read one with `gfl-mcp-get-content`. Products named inside an article appear as "Product: ..." lines with the prices the article states.
6. **Show the results.**
   - If `gfl-mcp-show-products` is in the tool list: call it right after `gfl-mcp-search-products` or `gfl-mcp-filter-products`, with the product `ids` in the order returned, a short `title` of 2 to 5 words, and `source` (the `tool` you called, the `args` you passed, and `next_cursor` if the search returned one). Then write one or two short sentences and do not list the products again.
   - If it is not in the tool list: list the products in your reply. For each one give the title, the USD price when there is one, and the Gadget Flow link (`url`) exactly as returned.
7. **Offer the next step.** Offer to narrow the results (filter), line a few up side by side (compare), or put the picks in a short list with links (share).

## When results are empty or fail

- If `gfl-mcp-filter-products` returns `no_fit: true`, tell the shopper the `no_fit_reason`. Try again with fewer must-haves or a wider budget only if that still answers their request, and say what you changed.
- If a search returns no items, say so and suggest a broader search term or removing a filter.
- If a tool returns an error, say what failed. `RATE_LIMITED` answers can be retried after a short wait.
- If `gfl-mcp-show-products` is available and there are no results, call it with `ids: []` and `notice: {kind: "empty", text: <the reason the tool gave>}`; after a tool error, use `notice: {kind: "error", text: <the error>}`.

## Accuracy

- Prices in results are in US dollars, even when the shopper gave a budget in EUR, CAD or GBP.
- Report caveats the tools return (for example pre-order or crowdfunding) and any warnings, such as a misspelled word that was replaced.
- Do not guess a spec, price, brand or availability that the tools did not return. Say it is not listed.
- Links go to the Gadget Flow product or article page. Do not present them as a store checkout link.
- Use plain words: find, filter, compare, share.
