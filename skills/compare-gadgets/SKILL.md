---
name: compare-gadgets
description: Compare two to five Gadget Flow products side by side on price, availability, brand, site score and specifications. Use when someone asks to compare gadgets, asks "which is better", "X vs Y", or wants the differences between products found on Gadget Flow.
---

# Compare Gadget Flow products

Use the Gadget Flow MCP server (`https://thegadgetflow.com/mcp`). Tools are read-only. Compare only products and values the tools return.

## Steps

1. **Get product ids.** `gfl-mcp-compare-products` takes `ids`: 2 to 5 different product ids from `gfl-mcp-search-products` or `gfl-mcp-filter-products`. If the shopper names products that are not in the conversation yet, find each one with `gfl-mcp-search-products` first and use the id of the matching result. If a name matches several products, ask which one.
2. **Compare.** Call `gfl-mcp-compare-products` with `ids`. To focus on what the shopper cares about, pass `attributes` (up to 20 spec names, for example `["Weight", "Battery life"]`).
3. **Read the result.**
   - `products`: each product's price, discount, availability, brand, site score, publication date, caveats and Gadget Flow `url`.
   - `rows`: specifications lined up by attribute. A `null` value means that product does not list the spec.
   - `missing`: ids that were not found.
   - `warnings`: for example specs that no compared product lists.
4. **Fill gaps only from the product page.** If a spec the shopper asked about is missing, you may read that product with `gfl-mcp-get-content` (`id`). If it is still not listed, say it is not listed. Never guess or fill in a typical value.
5. **Present the comparison.**
   - Make a table: one column per product, rows for price (USD), availability if listed, brand if listed, site score if listed, then the specs.
   - Leave cells blank or write "not listed" for `null`.
   - Add the Gadget Flow link for each product.
   - Then write one to three sentences on the differences that matter for what the shopper said they need, based only on the table. If the shopper gave no need, describe the differences without picking a winner.
6. **Offer to share.** Offer to put the comparison or the chosen product in a short list with links (see the `share-gadgets` skill).

## Notes

- Prices are in US dollars. Some are converted from another currency at the site's daily rate.
- Report caveats the tool returns, such as pre-order or crowdfunding.
- If an id is in `missing`, say which product could not be compared.
