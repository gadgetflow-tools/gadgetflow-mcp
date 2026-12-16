---
name: filter-gadgets
description: Narrow Gadget Flow products by budget, price range, category, brand, collection, use case, must-have features, availability, or current discount. Use when a shopper adds a budget, says "under", "between", "only", "with", names a brand or category, or asks to filter or sort gadget results.
---

# Filter Gadget Flow products

Use the Gadget Flow MCP server (`https://thegadgetflow.com/mcp`). Tools are read-only. Never invent slugs, ids, prices or specs.

## Which tool to use

- **`gfl-mcp-search-products`** for structured filters and sorting: `category`, `use_case`, `collection`, `brand` (one slug each), `price_min`, `price_max`, `currency`, `available_only`, `on_sale`, `sort` (`relevance`, `newest`, `price_asc`, `price_desc`), `limit` up to 20, and `cursor` for the next page.
- **`gfl-mcp-filter-products`** for a request in plain words with a budget and must-haves: `intent` (required), `budget_min`, `budget_max`, `currency`, `categories` (up to 5 slugs), `use_cases` (up to 5 slugs), `constraints` (up to 10 must-haves), `available_only`, `on_sale`, `limit` up to 10.
- **`gfl-mcp-get-taxonomy`** to get the slugs for `category`, `use_case`, `collection` or `brand`. Use `parent` to list the children of an entry in category or collection.

## Steps

1. **Keep what the shopper already found.** If results came from an earlier search, keep its query or intent and add the new filters.
2. **Budget and price.**
   - Put the shopper's budget in `price_max` / `price_min` (search) or `budget_max` / `budget_min` (filter). These apply to the price paid now.
   - If the budget is in euros, Canadian dollars or British pounds, set `currency` to `EUR`, `CAD` or `GBP`. Otherwise leave it as USD. With `gfl-mcp-filter-products`, a budget written in the request ("under 80 euros") is used when no budget is passed.
   - Prices in the results are always in US dollars. Products without a price are left out of price filters, budgets and price sorting; say so if it matters.
3. **Category, brand, use case, collection.** Look up the slug with `gfl-mcp-get-taxonomy` unless you already have it from an earlier result. A category includes its subcategories.
4. **Must-haves.** Pass them to `constraints` as words the product page would use, for example `["waterproof", "usb-c"]`. Constraints do not handle numbers, so check sizes, weights, battery life and similar numbers with `gfl-mcp-compare-products` or `gfl-mcp-get-content`, and drop products that do not meet the number.
5. **Availability.** If the shopper wants products they can buy now, set `available_only: true`. Gadget Flow does not track store stock, so do not promise stock.
6. **Current discount.** If the shopper asks only for products with a current discount, set `on_sale: true`.
7. **Sort.** Use `sort: "price_asc"` for lowest price first, `price_desc` for highest, `newest` for the latest products.
8. **Show the results** as the `find-gadgets` skill describes: use `gfl-mcp-show-products` when it is in the tool list, otherwise list them with title, USD price and the Gadget Flow `url`. Say which filters were applied.

## When nothing fits

- If `gfl-mcp-filter-products` returns `no_fit: true`, give the `no_fit_reason` and suggest the one change most likely to help (a higher budget, fewer must-haves, or a broader category). Do not silently drop a filter the shopper asked for.
- If a warning says only the closest matching products were checked, add a category or use case, or more specific words, and search again.
