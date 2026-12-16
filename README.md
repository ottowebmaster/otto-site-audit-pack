<p align="center">
  <img src="assets/banner.png" alt="Otto site audit pack: the five website fixes worth the most visits this week" width="100%">
</p>

<h3 align="center">The five website fixes worth the most visits this week, from your own data.<br><sub>Free: the prompts and skills are MIT licensed, and connecting Otto costs nothing.<br>Built and tested on Claude. The prompts also work in ChatGPT with Otto connected.</sub></h3>

<p align="center">
  <a href="https://ottowebmaster.com/mcp"><img src="https://img.shields.io/badge/Connect%20Otto%20to%20Claude-1E9CF3?style=for-the-badge" alt="Connect Otto to Claude"></a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-0b0b0b" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/skills-6-0b0b0b" alt="6 skills">
  <img src="https://img.shields.io/badge/prompts-7-0b0b0b" alt="7 prompts">
  <img src="https://img.shields.io/badge/version-0.1.10-0b0b0b" alt="version 0.1.10">
</p>

---

**TL;DR**

- **What:** 7 prompts and 6 skills that rank five website fixes from your own Search Console, Analytics, speed and Business Profile.
- **Why it's different:** The two 28-day windows don't share a day. A source that isn't connected is skipped. The audit doesn't invent five fixes from a thin site.
- **What you get:** Five fixes in order, then a draft title, a speed note, or review replies you haven't sent.
- **Start:** Connect Search Console or Analytics, then paste prompt 1 in [PROMPTS.md](PROMPTS.md).
- **Cost:** free. The prompts and skills are MIT licensed, and connecting Otto to Claude or ChatGPT costs nothing. The few steps that need Otto Pro are named under [Good to know](#good-to-know).

## See it

Ask for the two-minute site audit.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/result-dark.webp">
  <img src="assets/result-light.webp" alt="Demo site audit for Alex's plumbing: home title at position 8 with 12,400 impressions, an emergency page not indexed, and slow images on mobile">
</picture>

Each fix comes back as a draft. The live page is unchanged.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/next-dark.webp">
  <img src="assets/next-light.webp" alt="Demo next steps for Alex's site: a draft home title, an indexing request that waits for a yes, and speed work after that">
</picture>

The business in these pictures is invented. The numbers are demo data, not a customer.

## Quick start

1. [Connect Otto](https://ottowebmaster.com/mcp). It takes about a minute.
2. Paste the first prompt. You don't need the skills installed for that.
3. Say the next thing when you want it:

1. *"the 2-minute site audit"*
2. *"pages almost on page one"*
3. *"is my site fast enough"*

## Install the skills

**Claude Code**

```
/plugin marketplace add ottowebmaster/otto-site-audit-pack
/plugin install otto-site-audit-pack@otto-site-audit-pack
```

**Claude.ai or the Claude desktop app:** download the skill zips from the [latest release](https://github.com/ottowebmaster/otto-site-audit-pack/releases/latest), then go to Settings → Capabilities → Skills → Upload, one zip per skill.

## The skills

| Skill | What it does | Ask Claude |
| --- | --- | --- |
| `site-audit` | Audits a small business website from the Search Console, Analytics, page speed and Business Profile data Otto can read, then ranks at most five fixes by the visits at stake. A local profile check is included when Business Profile is connected. A LinkedIn-only ask stays on LinkedIn. Read-only until the user approves a specific draft. | *"audit my site"* |
| `search-and-social` | Connect what people search with what you post. Uses Search Console queries and pages, Google Business Profile search keywords, YouTube search terms and GA4 social traffic through Otto to find topics people search that your social content hasn't covered, the exact words to put in captions, titles and alt text, and which platforms and pages actually send visitors to your site. | *"what are people searching for"* |
| `message-check` | Check whether your website, bio and recent posts all say one clear thing, by reading your site and captions and comparing them with what people actually search to find you (Search Console via Otto), then return one positioning line, its proof, and what to stop saying. | *"audit our positioning"* |

## Also in the box

| Skill | What it does | Ask Claude |
| --- | --- | --- |
| `topic-finder` | Research what to make next by combining four kinds of evidence through the Otto MCP (what people search for in Google, what gets watched on YouTube (yours through Otto; other channels from what you paste), what people complain about online, and your own breakout posts) into a ranked topic list where every topic shows its proof. | *"research my niche"* |
| `profile-check` | Check the social profiles your content sends people to (Instagram first, then TikTok, YouTube, Facebook, LinkedIn, X; TikTok and X from screenshots) and propose the smallest changes so a visitor arriving from one post understands who you are, what you offer, and the one thing to do next. | *"check my profile"* |
| `linkedin-post` | Write a founder or expert LinkedIn post from something the author actually did, saw or decided, shaped by what has worked on your own LinkedIn (pulled through the Otto MCP), with an optional post image built in code, and publish or schedule it on your personal profile or Company Page only after you approve the exact text. | *"write a LinkedIn post"* |



## The prompts

7 prompts. The full text is in [PROMPTS.md](PROMPTS.md). Paste the first one before the rest.

| Prompt | What you get |
| --- | --- |
| 1. The 2-minute site audit | five fixes, the one with the most visits first. |
| 2. Pages almost on page one | five titles and meta descriptions for pages stuck in positions 5 to 15. |
| 3. Is my site fast enough? | three speed changes, smallest effort first. |
| 4. Blog posts people are already searching for | five post ideas from searches you already show up for. |
| 5. Local check for my Business Profile | the local numbers, draft review replies, and a short checklist. |
| 6. My monthly search report | one page on how people found the site this month. |
| 7. Just my LinkedIn | a profile check and one draft post, for when LinkedIn is all you have. |

### More examples

Prompt 2 rewrites the title of a page that is close to page one. The draft sits next to the current title, and the live page stays as it is (`site-audit`).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/title-dark.webp">
  <img src="assets/title-light.webp" alt="Demo title rewrite for Alex's plumbing: the current title Plumbing services next to the draft Emergency plumber same-day, with the live page unchanged">
</picture>

Demo data again: Alex's company is invented.

## Good to know

- **Read-only by default.** A post, a reply, a schedule or an ad change is shown first and waits for a yes.
- **What needs Otto Pro:** Only posting the LinkedIn draft from prompt 7 through Otto; on other plans you copy it and post it yourself. Everything else here only reads. A page edit, a blog post or a Business Profile reply is published through Otto only after your yes.
- **Your numbers.** Comparisons use your own posts and your own recent weeks. A thin account is described as thin.
- **Visuals are made in code** from your photos and posts. No generated faces.

## FAQ

<details>
<summary><b>Do I need an Otto account?</b></summary>

Yes. The audit reads the property you connected. If you only have LinkedIn, use prompt 7. The site prompts don't apply, and nothing invents a website. Connecting Otto and reading your accounts is free on every plan.
</details>

<details>
<summary><b>Will it edit my pages?</b></summary>

No. Titles, outlines and review replies are drafts until you approve them.
</details>

<details>
<summary><b>I have two sites.</b></summary>

The prompt asks which property before any numbers.
</details>

<details>
<summary><b>What if Search Console isn't connected?</b></summary>

That prompt says so and stops, or continues with the sources that are connected. It doesn't estimate rankings.
</details>

<details>
<summary><b>What data does the site audit use?</b></summary>

Search Console, Google Analytics, a mobile page-speed check and your Google Business Profile, from the property you connected. It doesn't crawl the site itself. A source that isn't connected is named and skipped.
</details>

<details>
<summary><b>How is it different from a generic SEO checklist?</b></summary>

It ranks at most five fixes by the visits at stake on your own site, comparing two 28-day windows that don't share a day. On a thin site it says so instead of inventing five fixes.
</details>

<details>
<summary><b>Does it check my Google Business Profile?</b></summary>

Yes, prompt 5: searches, calls and direction requests against the 28 days before, the keywords people use, and a draft reply for each review with no reply. Nothing is sent.
</details>

<details>
<summary><b>Does it work for LinkedIn?</b></summary>

Prompt 7 checks a LinkedIn Page or profile and drafts one post. A personal profile only shows posts Otto published, so it says so and doesn't invent reach. LinkedIn has no connect link: connect it in Otto's settings.
</details>

<details>
<summary><b>Is the Site audit pack free?</b></summary>

Yes. The prompts and skills are free and MIT licensed, and connecting Otto and reading your accounts is free on every plan. Posting, scheduling, comment auto-replies, the Otto app, and changing an ad, a budget or an audience through Otto are Otto Pro.
</details>

<details>
<summary><b>Is there a limit on Otto's free plan?</b></summary>

Yes. Without a paid Otto plan, Otto answers up to 25 data reads per workspace in any 24 hours. Checking what's connected doesn't count, and one prompt can use several reads. When they're used up, Otto says so, and reads come back as the 24 hours pass. Paid Otto plans raise or remove the limit.
</details>

<details>
<summary><b>Which Claude plan do I need?</b></summary>

Any plan, including Free. Claude lets Free, Pro, Max, Team and Enterprise accounts upload skills and add a custom connector such as Otto. Skills need code execution switched on in Claude's settings. The Free plan allows one custom connector, and Otto can be that one. On Team and Enterprise, an owner adds the connector for the organization first.
</details>

<details>
<summary><b>Does it work in ChatGPT, and do I need Claude Code?</b></summary>

The prompts work in Claude or ChatGPT with Otto connected, with nothing to install. The skills are for Claude, and you don't need Claude Code: in claude.ai or the desktop app, download the skill zips from the latest release and upload each one in Settings, Capabilities, Skills. In Claude Code, the two install commands above add the whole pack.
</details>

## License

MIT. Made by [Otto Webmaster](https://ottowebmaster.com). More packs and skills: every public Otto repo is at [github.com/ottowebmaster](https://github.com/ottowebmaster).
