# Sauna Affiliate Link Tracker

Single source of truth for every sauna-related affiliate link on The Sauna Protocol.

**Rule:** never paste a raw Amazon/brand URL into article copy. Put it here, then link through a redirect (Pretty Links on WordPress, or a redirect folder on your domain). When a program changes or a link breaks, update it here once and re-point the redirect.

## How to check link status
- Run `python3 projects/sauna-site/check_links.py` from the workspace root.
- It HEAD-requests every URL in the **Link** column and reports 200 / redirect / error / 404.
- Re-run weekly (or after any Amazon/brand program change).
- Status column: ✅ live · ⚠️ redirect/uncertain · ❌ dead

## Links

| # | Product / Program | Brand | Link (placeholder) | Status | Last checked | Notes |
|---|-------------------|-------|--------------------|--------|--------------|-------|
| 1 | _(to be chosen)_ | Amazon Associates | _(paste here)_ | ⏳ pending | — | Pick 3–5 accessories from your shortlist |
| 2 | _(to be chosen)_ | Amazon Associates | _(paste here)_ | ⏳ pending | — | |
| 3 | _(to be chosen)_ | Amazon Associates | _(paste here)_ | ⏳ pending | — | |
| 4 | Clearlight Saunas | Direct | _(apply at their site)_ | ⏳ pending | — | Apply + get approval |
| 5 | Sunlighten | Direct | _(apply at their site)_ | ⏳ pending | — | |
| 6 | HigherDOSE | ShareASale | _(apply)_ | ⏳ pending | — | 10% |
| 7 | SaunaSpace | Direct | _(apply)_ | ⏳ pending | — | 8% |
| 8 | Plunge (cold plunge) | Direct | _(apply)_ | ⏳ pending | — | 8% |
| 9 | Thorne Supplements | Impact | _(apply)_ | ⏳ pending | — | 15% |
| 10 | Almost Heaven Saunas | CJ Affiliate | _(apply)_ | ⏳ pending | — | 5% |

## Product selection criteria (pick from these)
- High-trust, well-reviewed accessories (sauna thermometer, hygrometer, ladle/bucket, towel, sauna headband, infrared heat mat, timer).
- Genuinely useful — not a "bro science" gimmick.
- Real affiliate link you've verified works.
- No fake claims. Every product card must link to a real product, not a placeholder.

## Maintenance checklist (weekly)
- [ ] Run link check script
- [ ] Update Status + Last checked columns
- [ ] Flag any ❌ for re-approval/replacement
- [ ] Verify Amazon Associates dashboard shows no broken links
