# Sundar skin knowledge base (draft, 2026-12-16)

The app's "brain", kept as data so the prototype can read it directly.

| File | What it holds |
| --- | --- |
| `concerns.json` | 5 skin types and 7 concerns (breakouts, dark spots and uneven tone, redness and sensitivity, oiliness and pores, dryness, fine lines, under-eye darkness). For each: visible signs, ingredients that help with strength and timing, what to avoid, and when to see a dermatologist. |
| `routine_rules.json` | Morning and night step order, ingredient clashes (for example retinol and acids not on the same night), how to start actives slowly, pregnancy-safe swaps, climate tweaks, and red flags that stop the app and refer to a doctor. |
| `products/US.json` | 24 products across cleanser, treatment, moisturizer and sunscreen, in budget, mid and premium tiers. |
| `products/IN.json` | 21 products for India, same structure. Notes that adapalene and tretinoin need a prescription there. |

The app picks the product file by the user's country. Adding a country means adding one file in `products/`.

## Before launch
- Check every price and ingredient list against current retailer pages (prices here are approximate).
- Have a dermatologist review `concerns.json` and `routine_rules.json`.
- Add more shade-friendly sunscreens and fragrance-free options for sensitive skin.
