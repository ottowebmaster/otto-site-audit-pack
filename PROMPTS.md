# Site & SEO audit: prompt pack

Use these with Otto connected in Claude or ChatGPT.

**How to use it**

1. Open Claude (or ChatGPT) with Otto connected. Not connected yet? Go to ottowebmaster.com/mcp and connect it first; it takes about a minute.
2. Paste prompt 1 first. It ranks the fixes. The others go deeper on one of them.
3. Each prompt pulls your numbers through Otto. Nothing on the site changes until you approve a draft.

For a site with Search Console, Analytics, or a Business Profile. If one of those isn't connected, the prompt says so and uses the rest.

## 1. The 2-minute site audit
*What you get: five fixes, the one with the most visits first.* Skill: `site-audit`

```
Use the site-audit skill. More than one site: ask which first. Audit it with Otto. Compare the last 28 days with the 28 days before, no shared day. Find pages that dropped, pages ranking in positions 5 to 15 with a weak click rate, and searches with impressions but no page that answers them. Check whether the top 10 pages are indexed. Mobile speed on the home page and the top 3 landing pages. From Analytics, which landing pages lead to an action. If the top pages show no actions, say tracking may be the finding and don't invent any. Business Profile, if connected: searches, calls, direction requests, reviews with no reply. Five fixes ranked by the visits at stake. For each: the evidence, the change, and whether Otto can draft it. Don't change the site. A missing source: say so and carry on. One next step.
```

## 2. Pages almost on page one
*What you get: five titles and meta descriptions for pages stuck in positions 5 to 15.* Skill: `site-audit`

```
Use the site-audit skill. If more than one site is connected, ask which one before any numbers. Using Search Console through Otto, find pages ranking in positions 5 to 15 on searches with real impressions, last 28 days. For the top 5, rewrite the title and the meta description, and say what the page should add so it answers the search. If Search Console isn't connected, say so and stop. Don't change the pages. End with one next step.
```

## 3. Is my site fast enough?
*What you get: three speed changes, smallest effort first.* Skill: `site-audit`

```
Use the site-audit skill. If more than one site is connected, ask which one before any numbers. Run a mobile speed check through Otto on my home page and my three most visited pages. Say what's slow in plain words and the three changes that would help most, smallest effort first. If the check returns a score but not the causes, say that and don't invent the three changes. If a page can't be checked, say so and do the others. Don't change the site. End with one next step.
```

## 4. Blog posts people are already searching for
*What you get: five post ideas from searches you already show up for.* Skill: `topic-finder`

```
Use the topic-finder skill. If more than one site is connected, ask which one before any numbers. Using Search Console through Otto, find searches from the last 28 days where my site shows up but has no page that answers the question. Give me 5 post ideas, each with the search, a title and an outline. If the queries are the brand name, or every search already has a page, say so and don't invent a topic. If Search Console isn't connected, say so and stop. Drafts only. End with one next step.
```

## 5. Local check for my Business Profile
*What you get: the local numbers, draft review replies, and a short checklist.* Skill: `site-audit`

```
Use the site-audit skill. If more than one Business Profile is connected, ask which one before any numbers. Using Otto, check it: searches, calls and direction requests, last 28 days against the 28 before. The keywords people use. Reviews with no reply: draft a reply for each, and don't send them. A short checklist: categories, photos, posts, hours. If Business Profile isn't connected, say so and give me the connect link. Next step: ask which replies to keep.
```

## 6. My monthly search report
*What you get: one page on how people found the site this month.* Skill: `search-and-social`

```
Use the search-and-social skill. If more than one site is connected, ask which one before any numbers. Give me a one-page monthly report through Otto: clicks and impressions against the previous 28 days, top searches, top pages, pages that grew or dropped, and visitors from social. Three things to do next month. If a source isn't connected, say so and use the rest. End with one next step.
```

## 7. Just my LinkedIn
*What you get: a profile check and one post, from LinkedIn alone.* Skill: `profile-check`

```
Use the profile-check skill, then the linkedin-post skill. If more than one LinkedIn Page or profile is connected, ask which one before any numbers. Using Otto, check that profile the way a stranger would: what it says I do, who it is for, and the one next step. Then write one post in that voice from something the recent posts actually did. On a personal profile, Otto only sees posts it published: if there are none, say so and don't invent what they did. Don't publish it. If LinkedIn isn't connected, say so and tell me to connect it in Otto's settings (there is no connect link for it). End with one next step.
```

**Next step to show at the end of the page:** These prompts only read. A page edit, a blog post or a Business Profile reply is published through Otto only after your yes. Posting the LinkedIn draft from prompt 7 through Otto is Otto Pro; on other plans you copy it and post it yourself.
