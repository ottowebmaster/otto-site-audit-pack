---
name: site-audit
description: Audits a small business website from the Search Console, Analytics, page speed and Business Profile data Otto can read, then ranks at most five fixes by the visits at stake. A local profile check is included when Business Profile is connected. A LinkedIn-only ask stays on LinkedIn. Read-only until the user approves a specific draft. Use when someone says "audit my site", "SEO audit", "what should I fix on my website", "why did my traffic drop", or "check my Google Business Profile".
license: MIT
---

# Site audit

Ranks what to fix on one site by the visits each fix can affect. Search comes first when Search Console is connected; Analytics covers the rest. The ranking is `audit.py` in this folder, not a judgement made by hand. A change is shown as a draft and waits for a yes. This skill does not publish it.

## Setup

Follow "How every skill talks to the user" in this folder's `otto-rules.md`.

1. **Workspace.** `otto_list_workspaces` if available. Several: ask which, once, and pass its id on every call.
2. **What they asked.** "My site", "SEO", "traffic dropped" or nothing narrower: the website audit. "Google Business Profile" or "my listing": the same audit, and lead with the local block. "LinkedIn only": skip the website pull and do the LinkedIn path at the end.
3. **Connections.** `otto_list_connections`. Note `gsc`, `ga4`, `gbp`. Several sites or properties: ask which, once. Confirm the site in one line ("I'll audit example.com") before any page-speed call.
4. **Not connected.** Search Console missing: `otto_connect_link` source `search_console`, then continue on Analytics if that is connected. Neither Search Console nor Analytics: give the connect link and stop. Don't crawl the site yourself.

## Pull

Today is the date the client gives. The current window is the 28 days ending yesterday. The previous window is the 28 days before that. The two windows do not share a day.

Save each result and build `pulls.json` in the shape `audit.py` documents:

1. **Search, when `gsc` is connected.** `gsc_list_sites`. One selected property: use it, and name it before any page-speed call. Several selected: ask which, once. Then `gsc_search_analytics` twice for each of these, current window and previous: no dimensions (the totals), `dimensions: ["page"]` with `rowLimit` 500, and current only with `dimensions: ["query","page"]` and `rowLimit` 500. If `truncated` is true, call again with `startRow` set to the rows already saved and append, until it isn't (or 3 extra pages, then say the list was cut). Never add a truncated page list up into a total. Then `gsc_list_sitemaps`, and `gsc_url_inspection` on the 10 pages with the most impressions.
2. **Analytics, when `ga4` is connected.** `ga4_landing_pages` and `ga4_traffic_sources` for the current window. Landing pages again for the previous window when the call is cheap; if it fails, leave `landing_prev` out.
3. **Speed.** `psi_analyze_url` with `strategy: "mobile"` on the home page and the three landing pages with the most sessions. One URL at a time.
4. **Business Profile, when `gbp` is connected.** `gbp_list_locations`. Several: ask which. Then `gbp_location_details`, `gbp_daily_metrics` for both windows, `gbp_search_keywords` and `gbp_list_reviews` (`rowLimit` 20).

A call returns `ok: false`: one line on what didn't load, leave that key null, and carry on. Never invent a click, an impression or a score.

## Do

1. Run `py audit.py pulls.json` (`python3` where `py` isn't there). It prints the flags, at most five fixes in order, the rest under `also`, and a local block. Every stake has a formula. Use those numbers. Don't re-rank.
2. For each of the five, write the change in one sentence the user could approve:
   - a title and meta line, for a page ranking in positions 5 to 15 with a weak click rate;
   - the page that dropped, and the previous versus current clicks;
   - a page that isn't indexed, from the inspection result;
   - a slow mobile largest paint, in seconds;
   - a search with impressions and no page that answers it.
3. Say whether Otto can apply it, and stop there until the user says yes to that exact draft:
   - a page title or meta on a site Otto can edit: show the new title and the page;
   - a missing page: a blog draft, not a published post;
   - a Business Profile post: the post text;
   - a sitemap: the sitemap URL that would be submitted.
   A yes applies only the draft they approved. Indexing requests, sitemap deletes and review replies are not part of this audit.

**Local.** When Business Profile is connected, read `local-checklist.md` and fill it from the pull. Drafts only.

**Little data.** When `audit.py` sets `little_data`, say the site had too few impressions to rank fixes by search, and show what it did return. Don't turn a thin site into five confident fixes.

**LinkedIn only.** `linkedin_page_list` and `linkedin_profile_list`. One page: use it. Several: ask which. `linkedin_page_insights` for the current 28 days. Report followers, views and the one post gap you can see. No score, no `audit.py`. A personal profile has posts Otto published and no analytics: say that, and don't invent reach.

## Output

Visual by default; chat if settings say `output: chat`.

```markdown
**<Verdict, written last: the one fix with the most visits at stake, and the window.>**

<site>, <Mon D> to <Mon D> against the 28 days before.
| # | Fix | At stake | Evidence |
|---|---|---|---|
| 1 | <one sentence> | <n> <clicks / visits> | <formula> |

<The change, as a draft, under the row it belongs to.>
<Local block, when Business Profile was connected.>
<One line per source that didn't load.>

Next: say yes to one draft, or say *write the page* for the title change.
Saved: <file>.
```

**Save** `pulls.json` and the five fixes to `social-data/reports/site-audit-<YYYY-MM-DD>.md`. With no folder, the block above is the copy.

## Never

- Crawl a site, or fetch any URL that isn't the one the user confirmed.
- Invent a click, an impression, a position or a speed number.
- Submit a sitemap, request indexing, reply to a review, publish a page or create a Business Profile post before the user has said yes to that draft.
- Treat a LinkedIn profile's missing analytics as zero reach.
