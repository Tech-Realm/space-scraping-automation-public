# ats-job-boards

Pull job postings from public job boards that embed JSON (Next.js __NEXT_DATA__, Paylocity pageData) with plain HTTP, for lead research.

## Goal

A list of current postings (company, title, location, posted date) from public boards, without a browser.

## Routes (free first)

1. `local` (local): `python3 code/ats_extract.py <url>` - plain HTTP, no account

## Steps

1. Try plain HTTP first: `curl -s -A 'Mozilla/5.0' <board url> | head` and look for `__NEXT_DATA__` or `window.pageData`.
2. Extract: `python3 code/ats_extract.py <url-or-saved.html>` (prints one JSON job per line).
3. Check freshness on the job's own detail page: list pages can show a new date for an old repost.
4. Find the hiring manager separately (company site, public contact pages); treat aggregator contacts as unverified.

## Edge cases

- Big boards (Indeed, ZipRecruiter, Glassdoor) usually return 403 to scripts; some smaller boards and ATSs work with plain HTTP.
- iSolved/ApplicantPro boards expose a JSON endpoint per domain id; Rippling uses __NEXT_DATA__; Jobvite serves a plain HTML table.
- Shared search budgets run dry when many agents search in parallel: save web searches for finding people.

## Don'ts

- Don't scrape behind logins or ignore a site's terms.
- Don't store personal contact data you don't need.
