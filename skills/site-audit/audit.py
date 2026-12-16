"""Rank website fixes by traffic at stake, from Otto tool results.

Used by the site-audit skill. Python 3.10+, standard library only, no network.

    py audit.py pulls.json            (python3 elsewhere)

pulls.json holds the raw tool results the skill pulled (each may be the whole
tool result object or just its rows list):

{
  "today": "2026-12-15",
  "site": "sc-domain:example.com",           # the Search Console property, or the site URL
  "gsc": null | {
    "totals_cur": <gsc_search_analytics, no dimensions>,
    "totals_prev": <same, previous 28 days>,
    "pages_cur": <dimensions ["page"]>, "pages_prev": <same, previous 28 days>,
    "query_page_cur": <dimensions ["query","page"]>
  },
  "ga4": null | {"landing_cur": <ga4_landing_pages>, "landing_prev": <optional>},
  "inspections": {"<url>": <gsc_url_inspection>, ...},
  "sitemaps": null | <gsc_list_sitemaps>,
  "psi": {"<url>": <psi_analyze_url>, ...},
  "gbp": null | {"metrics_cur": <gbp_daily_metrics>, "metrics_prev": <...>,
                 "reviews": <gbp_list_reviews>, "details": <gbp_location_details>,
                 "keywords": <gbp_search_keywords>}
}

Prints JSON: flags, the click-rate target, up to five fixes in order, the rest
under "also", a local block and plain notes. Every stake carries its formula.
"""
import json
import statistics
import sys
from urllib.parse import urlparse

LITTLE_DATA_IMPRESSIONS = 500   # site impressions in 28 days below this: too little search data
MIN_PAGE_IMPRESSIONS = 100      # a page needs this many impressions for a click-rate fix
MIN_QUERY_IMPRESSIONS = 100     # a search needs this many impressions to count as a gap
MIN_DROP_CLICKS = 10            # a page needs this many clicks before to count as a drop
DROP_SHARE = 0.7                # dropped = now at or under 70% of before
TOO_NEW_SHARE = 0.25            # previous window under 25% of this one: too new to compare
CONCENTRATION_SHARE = 0.6       # one page with 60%+ of clicks
MIN_LANDING_SESSIONS = 50
MAX_PER_TYPE = 3
FIVE = 5

GA4_DEFAULT_METRICS = ["sessions", "engagedSessions", "bounceRate", "averageSessionDuration", "conversions"]
INDEXED_STATES = ("Submitted and indexed", "Indexed, not submitted in sitemap")
HARMLESS_STATES = ("Page with redirect", "Alternate page with proper canonical tag")


def rows_of(x):
    if x is None:
        return []
    if isinstance(x, list):
        return x
    if isinstance(x, dict):
        for k in ("rows", "points"):
            if k in x and isinstance(x[k], list):
                return x[k]
    return []


def ok(x):
    return isinstance(x, (dict, list)) and not (isinstance(x, dict) and x.get("ok") is False)


def host_path(url):
    p = urlparse(url)
    host = (p.netloc or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = p.path or "/"
    return host, path


def path_of(url_or_path):
    if url_or_path.startswith("http"):
        return host_path(url_or_path)[1]
    return url_or_path.split("?")[0] or "/"


def site_host(site):
    if not site:
        return ""
    s = site.replace("sc-domain:", "https://") if site.startswith("sc-domain:") else site
    return host_path(s if "//" in s else "https://" + s)[0]


def gsc_pages(x):
    out = {}
    for r in rows_of(x):
        url = r["keys"][0]
        d = out.setdefault(url, {"clicks": 0, "impressions": 0, "pos_w": 0.0})
        d["clicks"] += r.get("clicks", 0)
        d["impressions"] += r.get("impressions", 0)
        d["pos_w"] += r.get("position", 0) * r.get("impressions", 0)
    for d in out.values():
        imp = d["impressions"]
        d["ctr"] = d["clicks"] / imp if imp else 0.0
        d["position"] = d["pos_w"] / imp if imp else None
        del d["pos_w"]
    return out


def gsc_total(x):
    r = rows_of(x)
    if not r:
        return {"clicks": 0, "impressions": 0, "ctr": 0.0, "position": None}
    return {k: r[0].get(k) for k in ("clicks", "impressions", "ctr", "position")}


def ga4_pages(x):
    metrics = (x.get("metrics") if isinstance(x, dict) else None) or GA4_DEFAULT_METRICS
    out = {}
    for r in rows_of(x):
        page = r["dimensionValues"][0]["value"]
        if page in ("(not set)", ""):
            continue
        vals = dict(zip(metrics, (float(m["value"]) for m in r["metricValues"])))
        d = out.setdefault(path_of(page), {"sessions": 0.0, "engaged": 0.0, "key_events": 0.0})
        d["sessions"] += vals.get("sessions", 0)
        d["engaged"] += vals.get("engagedSessions", 0)
        d["key_events"] += vals.get("conversions", vals.get("keyEvents", 0))
    return out


def pct(a, b):
    return round(100 * a / b) if b else None


def main(path):
    data = json.load(open(path, encoding="utf8"))
    host = site_host(data.get("site", ""))
    notes, fixes, local = [], [], None
    flags = {"search_console": bool(data.get("gsc")), "analytics": bool(data.get("ga4"))}

    ga = ga4_pages(data["ga4"]["landing_cur"]) if data.get("ga4") and ok(data["ga4"].get("landing_cur")) else {}
    if data.get("ga4") and not ga:
        notes.append("Analytics returned no landing pages for the window.")

    target = None
    pages_cur = pages_prev = {}
    if data.get("gsc"):
        g = data["gsc"]
        tc, tp = gsc_total(g.get("totals_cur")), gsc_total(g.get("totals_prev"))
        pages_cur, pages_prev = gsc_pages(g.get("pages_cur")), gsc_pages(g.get("pages_prev"))
        flags["clicks_cur"], flags["clicks_prev"] = tc["clicks"], tp["clicks"]
        flags["impressions_cur"], flags["impressions_prev"] = tc["impressions"], tp["impressions"]
        flags["little_data"] = (tc["impressions"] or 0) < LITTLE_DATA_IMPRESSIONS
        flags["too_new_to_compare"] = (tp["impressions"] or 0) < TOO_NEW_SHARE * (tc["impressions"] or 0)

        # click-rate target: the site's own top pages, home page left out (people searching the name click it anyway)
        top = [d["ctr"] for u, d in pages_cur.items()
               if d["position"] is not None and d["position"] < 5 and d["impressions"] >= 50 and host_path(u)[1] != "/"]
        if len(top) >= 3:
            target = {"value": statistics.median(top),
                      "basis": f"median click rate of your {len(top)} pages in positions 1 to 4 (home page left out)"}
        elif tc["impressions"]:
            target = {"value": tc["ctr"], "basis": "your site's average click rate (fewer than 3 pages rank in positions 1 to 4)"}

        if tc["clicks"]:
            best = max(pages_cur.items(), key=lambda kv: kv[1]["clicks"], default=None)
            if best and best[1]["clicks"] / tc["clicks"] >= CONCENTRATION_SHARE:
                flags["concentration"] = {"page": best[0], "share_pct": pct(best[1]["clicks"], tc["clicks"]),
                                          "clicks": best[1]["clicks"], "of": tc["clicks"]}

        if not flags["too_new_to_compare"]:
            moves = [(u, pages_cur.get(u, {}).get("clicks", 0) - pages_prev.get(u, {}).get("clicks", 0))
                     for u in set(pages_cur) | set(pages_prev)]
            flags["movers"] = [{"page": u, "click_change": d} for u, d in sorted(moves, key=lambda m: abs(m[1]), reverse=True)[:3] if d]

        qp = rows_of(g.get("query_page_cur"))
        by_page_q = {}
        for r in qp:
            by_page_q.setdefault(r["keys"][1], []).append(r)

        if not flags["little_data"] and target:
            t = target["value"]
            for u, d in pages_cur.items():
                if d["position"] and 5 <= d["position"] <= 15 and d["impressions"] >= MIN_PAGE_IMPRESSIONS and d["ctr"] < t:
                    stake = round(d["impressions"] * (t - d["ctr"]))
                    if stake < 1:
                        continue
                    qs = sorted(by_page_q.get(u, []), key=lambda r: -r["impressions"])[:3]
                    fixes.append({"type": "click_rate", "page": u, "stake": stake, "stake_kind": "estimate",
                                  "formula": f"{d['impressions']} impressions x ({t*100:.1f}% target - {d['ctr']*100:.1f}% now)",
                                  "evidence": {"impressions": d["impressions"], "clicks": d["clicks"],
                                               "ctr_pct": round(d["ctr"] * 100, 1), "position": round(d["position"], 1)},
                                  "top_queries": [{"query": r["keys"][0], "impressions": r["impressions"],
                                                   "position": round(r["position"], 1)} for r in qs]})

            # searches with impressions but no page that ranks well
            agg = {}
            for r in qp:
                q = agg.setdefault(r["keys"][0], {"impressions": 0, "clicks": 0, "best": 999.0, "page": None})
                q["impressions"] += r["impressions"]
                q["clicks"] += r["clicks"]
                if r["position"] < q["best"]:
                    q["best"], q["page"] = r["position"], r["keys"][1]
            for q, d in agg.items():
                if d["impressions"] >= MIN_QUERY_IMPRESSIONS and d["best"] > 15:
                    stake = round(d["impressions"] * t - d["clicks"])
                    if stake >= 1:
                        fixes.append({"type": "search_gap", "query": q, "page": d["page"], "stake": stake,
                                      "stake_kind": "estimate",
                                      "formula": f"{d['impressions']} impressions x {t*100:.1f}% target - {d['clicks']} clicks now",
                                      "evidence": {"impressions": d["impressions"], "clicks": d["clicks"],
                                                   "best_position": round(d["best"], 1)}})

        if not flags["little_data"] and not flags["too_new_to_compare"]:
            for u, p in pages_prev.items():
                c = pages_cur.get(u, {"clicks": 0, "impressions": 0, "position": None})
                if p["clicks"] >= MIN_DROP_CLICKS and c["clicks"] <= DROP_SHARE * p["clicks"]:
                    fixes.append({"type": "drop", "page": u, "stake": p["clicks"] - c["clicks"], "stake_kind": "measured",
                                  "formula": f"{p['clicks']} clicks before - {c['clicks']} now",
                                  "evidence": {"clicks_before": p["clicks"], "clicks_now": c["clicks"],
                                               "impressions_before": p["impressions"], "impressions_now": c["impressions"],
                                               "position_before": round(p["position"], 1) if p["position"] else None,
                                               "position_now": round(c["position"], 1) if c.get("position") else None}})
        if flags["too_new_to_compare"] and not flags["little_data"]:
            notes.append("Too new to compare: the 28 days before had under a quarter of this window's impressions.")
    else:
        notes.append("Search Console is not connected: fixes are ranked by Analytics visits, not search clicks.")

    # weak landing pages (own median engagement rate)
    rated = {p: d for p, d in ga.items() if d["sessions"] >= MIN_LANDING_SESSIONS}
    if len(rated) >= 5:
        med = statistics.median(d["engaged"] / d["sessions"] for d in rated.values())
        flags["engagement_median_pct"] = pct(med, 1)
        for p, d in rated.items():
            rate = d["engaged"] / d["sessions"]
            if rate < med - 0.15:
                stake = round(d["sessions"] * (med - rate))
                fixes.append({"type": "weak_landing", "page": p, "stake": stake, "stake_kind": "estimate",
                              "unit": "engaged visits",
                              "formula": f"{int(d['sessions'])} visits x ({med*100:.0f}% usual engaged - {rate*100:.0f}% here)",
                              "evidence": {"sessions": int(d["sessions"]), "engaged_pct": pct(rate, 1),
                                           "key_events": int(d["key_events"])}})

    def exposure(url):
        p = path_of(url)
        if p in ga:
            return int(ga[p]["sessions"]), "Analytics visits"
        d = pages_cur.get(url)
        return (d["clicks"], "search clicks") if d else (0, "")

    def prev_clicks(url):
        return pages_prev.get(url, {}).get("clicks", 0)

    critical = []
    for url, res in (data.get("inspections") or {}).items():
        if not ok(res):
            notes.append(f"Index check failed for {url}.")
            continue
        st = ((res.get("inspection") or {}).get("inspectionResult") or {}).get("indexStatusResult") or {}
        state, verdict = st.get("coverageState", ""), st.get("verdict", "")
        if state in INDEXED_STATES or verdict == "PASS":
            gc, uc = st.get("googleCanonical"), st.get("userCanonical")
            if gc and uc and gc != uc:
                notes.append(f"{url}: Google picked {gc} as the main version, not the page's own choice {uc}.")
            continue
        if state in HARMLESS_STATES:
            notes.append(f"{url}: {state} (fine if this address is meant to forward).")
            continue
        pc = prev_clicks(url)
        exp, unit = exposure(url)
        item = {"type": "not_indexed", "page": url, "evidence": {"coverage": state, "verdict": verdict,
                                                                  "last_crawl": st.get("lastCrawlTime")}}
        if pc:
            item.update(stake=pc, stake_kind="measured", formula=f"{pc} search clicks in the 28 days before")
            fixes.append(item)
        else:
            item.update(stake=exp, stake_kind="exposed", unit=unit,
                        formula=f"{exp} {unit} this window (not a gain estimate)")
            critical.append(item)

    sm = data.get("sitemaps")
    if sm is not None and ok(sm):
        lst = sm.get("sitemaps", []) if isinstance(sm, dict) else []
        if not lst:
            critical.append({"type": "no_sitemap", "page": None, "stake": None, "stake_kind": "not measurable",
                             "formula": "no sitemap submitted", "evidence": {}})
        for s in lst:
            if str(s.get("errors", "0")) not in ("0", ""):
                critical.append({"type": "sitemap_errors", "page": s.get("path"), "stake": None,
                                 "stake_kind": "not measurable", "formula": f"{s.get('errors')} errors",
                                 "evidence": {"errors": s.get("errors"), "warnings": s.get("warnings")}})

    top3 = sorted(ga.items(), key=lambda kv: -kv[1]["sessions"])[:3]
    top_paths = {"/"} | {p for p, _ in top3}
    for url, res in (data.get("psi") or {}).items():
        if not ok(res):
            notes.append(f"Speed check failed for {url}.")
            continue
        r = res.get("result", {})
        lcp = (r.get("coreWebVitals") or {}).get("lcp") or {}
        src = res.get("source", "unknown")
        if lcp.get("category") == "slow":
            exp, unit = exposure(url)
            item = {"type": "slow_mobile", "page": url, "stake": exp, "stake_kind": "exposed", "unit": unit,
                    "formula": f"{exp} {unit} this window land on a slow page (not a gain estimate)",
                    "evidence": {"lcp_s": round(lcp.get("value", 0) / 1000, 1), "source": src,
                                 "performance": (r.get("scores") or {}).get("performance")}}
            (critical if path_of(url) in top_paths else fixes).append(item)
        elif lcp.get("category") == "average":
            notes.append(f"{url}: mobile largest paint {lcp.get('value', 0)/1000:.1f} s ({src}), middling, not a top fix.")

    if data.get("gbp"):
        b = data["gbp"]
        def sums(x):
            s = {}
            for p in rows_of(x):
                s[p["metric"]] = s.get(p["metric"], 0) + (p.get("value") or 0)
            return s
        cur, prev = sums(b.get("metrics_cur")), sums(b.get("metrics_prev"))
        imp = lambda s: sum(v for k, v in s.items() if k.startswith("BUSINESS_IMPRESSIONS"))
        revs = rows_of(b.get("reviews")) if ok(b.get("reviews")) else None
        det = (b.get("details") or {}).get("location", {}) if ok(b.get("details")) else {}
        web = det.get("websiteUri")
        local = {"views_cur": imp(cur), "views_prev": imp(prev),
                 "calls_cur": cur.get("CALL_CLICKS", 0), "calls_prev": prev.get("CALL_CLICKS", 0),
                 "directions_cur": cur.get("BUSINESS_DIRECTION_REQUESTS", 0),
                 "directions_prev": prev.get("BUSINESS_DIRECTION_REQUESTS", 0),
                 "website_clicks_cur": cur.get("WEBSITE_CLICKS", 0), "website_clicks_prev": prev.get("WEBSITE_CLICKS", 0),
                 "reviews_loaded": revs is not None,
                 "unreplied": [r.get("reviewId") for r in (revs or []) if not r.get("reply")],
                 "keywords_loaded": ok(b.get("keywords")), "website_on_profile": web}
        if web and host and site_host(web) != host:
            fixes.append({"type": "profile_wrong_site", "page": web, "stake": local["website_clicks_cur"],
                          "stake_kind": "measured", "formula": f"{local['website_clicks_cur']} profile website clicks go elsewhere",
                          "evidence": {"profile_links_to": site_host(web), "audited_site": host}})

    if ga and sum(d["key_events"] for d in ga.values()) == 0:
        critical.append({"type": "no_key_events", "page": None, "stake": None, "stake_kind": "not measurable",
                         "formula": "0 key events on every landing page", "evidence": {}})

    # one row per page: the finding with the biggest stake leads, the others ride along as evidence
    def merge(items):
        out, seen = [], {}
        for f in sorted(items, key=lambda f: -(f["stake"] or 0)):
            k = path_of(f["page"]) if f.get("page") and f["type"] != "search_gap" else None
            if k and k in seen:
                seen[k].setdefault("also_found", []).append({x: f[x] for x in ("type", "stake", "stake_kind", "formula", "evidence")})
                continue
            if k:
                seen[k] = f
            out.append(f)
        return out, seen
    fixes, seen = merge(fixes)
    rest = []
    for c in critical:
        k = path_of(c["page"]) if c.get("page") else None
        if k and k in seen:
            seen[k].setdefault("also_found", []).append({x: c[x] for x in ("type", "stake", "stake_kind", "formula", "evidence")})
        else:
            rest.append(c)
    critical, _ = merge(rest)

    if flags.get("little_data"):
        flags.pop("concentration", None)

    # order: measured and estimated by stake, at most 3 of a type; then up to 2 critical items take the last places
    fixes.sort(key=lambda f: -(f["stake"] or 0))
    chosen, also, per = [], [], {}
    for f in fixes:
        if per.get(f["type"], 0) < MAX_PER_TYPE and len(chosen) < FIVE:
            chosen.append(f)
            per[f["type"]] = per.get(f["type"], 0) + 1
        else:
            also.append(f)
    critical.sort(key=lambda f: -(f["stake"] or 0))
    room = FIVE - min(2, len(critical))
    also = chosen[room:] + also
    chosen = chosen[:room] + critical[:2]
    also += critical[2:]
    for i, f in enumerate(chosen, 1):
        f["rank"] = i

    print(json.dumps({"flags": flags, "target": target, "fixes": chosen, "also": also[:10],
                      "local": local, "notes": notes}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
