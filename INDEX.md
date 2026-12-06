<!-- lp:generated:start -->
# Scraping & automation (public packs): pack index

Space `scraping-automation-public` · category data-growth · visibility public-approved · owner waleed

## scraping-automation

### actor-template 1.1.0

An Apify-style actor in plain Python: input schema -> polite crawl (robots.txt, delay, same host) -> dataset items in Apify's local storage layout. Runs locally or as a container.

Goal: A reusable actor skeleton that turns an input (start URLs, limits) into a dataset of page items, runnable locally and deployable to Apify unchanged in shape.

- path: `actor-template/`
- keys: none
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 1/1 via local · reliability 6/6

### ats-job-boards 1.1.0

Pull job postings from public job boards that embed JSON (Next.js __NEXT_DATA__, Paylocity pageData) with plain HTTP, for lead research.

Goal: A list of current postings (company, title, location, posted date) from public boards, without a browser.

- path: `ats-job-boards/`
- keys: none
- tools: python3, curl
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via local · reliability 7/7

### google-maps-leads 1.1.0

Business leads from Google Maps via an Apify places actor: search terms + city -> places -> deduped, phone-normalized leads CSV.

Goal: A CSV of unique businesses (name, category, address, phone, website, rating) for a search and area, ready for outreach or a merchant directory.

- path: `google-maps-leads/`
- keys: APIFY_TOKEN
- tools: python3
- tested with: claude-opus-5-5
- checks: L2 test-verified · 2/2 via osm-overpass · reliability 3/5
<!-- lp:generated:end -->
