# Local checklist

Use this only when Business Profile is connected, for the location already chosen. Fill every row from the pull. A field that did not load stays blank.

Views, calls and direction requests come from the `local` block `audit.py` prints (`views_cur`, `views_prev`, `calls_cur`, `calls_prev`, `directions_cur`, `directions_prev`). Copy them only when `gbp_daily_metrics` loaded. A failed metrics call stays blank.

## Read

Already in the pull: `gbp_location_details`, `gbp_daily_metrics`, `gbp_search_keywords`, `gbp_list_reviews`.

Posts are a separate read. Call `gbp_list_local_posts` for that `locationId`. On `ok: false`, say posts did not load.

`gbp_list_reviews` can fail while the profile is connected. Say so and ask the user to paste the reviews. Leave the reply drafts blank until they do.

## Checks

**Categories.** From `gbp_location_details`: the primary category name, and any further names inside `categories`. When the primary name is missing, say it did not come back. A category you write down has to be one the details, or `brand/offer.md`, already uses.

**Photos.** This pull has no photo list. Ask whether the profile has a logo, a cover, and photos of the place or the work. Leave the count blank until the user answers.

**Posts.** From `gbp_list_local_posts`: how many came back, and the date on each post when the result includes one. An empty list means no posts came back.

**Hours.** From `regularHours` on the location. List each open period that came back, with its open and its close. When hours are missing, or a period has no close, say that. Leave any day the details omit off the list.

**Reviews with no reply.** A review whose `reply` is null or absent. The `local` block's `unreplied` ids are these reviews. One draft per review.

## Drafts

A reply uses that review's `comment`. Use `reviewer` only when the pull includes it. An empty comment gets a short thanks and nothing the review did not say. A missing name stays off the draft.

A post draft is one short update, and only when the post list came back empty. Write it from a keyword `gbp_search_keywords` returned, or from `brand/offer.md` when that file exists. When neither is there, skip the draft and say there is nothing to write it from.

Show the text and stop. Leave every reply unsent. Leave the post as text. Do not call `gbp_reply_review`, `gbp_create_local_post`, `gbp_update_local_post`, `gbp_delete_local_post` or `gbp_delete_review_reply`. `gbp_create_local_post` publishes as soon as it is called.

## What to show

Views, calls, direction requests: the copied pair for this window and the 28 days before, or blank.

| Check | What came back | Draft |
|---|---|---|
| Categories | | |
| Photos | | |
| Posts | | |
| Hours | | |
| Reviews with no reply | | one reply each, under the table |
