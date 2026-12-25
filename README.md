# Zopair Free Tools

A zero-server, phone-first customer-discovery hub. Visitors arrive through a real problem, try a useful browser tool, then choose whether the related paid product fits their needs.

## Customer path
1. Discover a problem-specific free tool.
2. Use it immediately, without signup or file upload.
3. Review the relevant full product only if the free tool solves a real need.

## Included tools
- Hotel booking-channel commission estimator.
- Gross profit and margin calculator.
- Exact-row CSV duplicate checker (up to 5 MB; not a full CSV parser).
- CV content checklist (not an ATS score or hiring prediction).

The page is Arabic-first (RTL) with an English toggle and responsive phone layout.

## Architecture
```mermaid
flowchart TD
  A[Search / social / referral] --> B[Problem-led landing page]
  B --> C[Free browser utility]
  C --> D[User validates usefulness]
  D --> E[Relevant Gumroad product page]
  C -. local-only processing .-> F[No server / no upload]
```

## Run and test
Open `index.html` in a modern browser. No build step, package manager, backend, account, or API key is required.

```bash
python -m unittest discover -s tests -v
```

## Privacy and limitations
- No analytics, tracking pixels, cookies, external JavaScript libraries, or third-party runtime requests.
- Calculations, CSV reading and pasted CV text are processed locally in the browser.
- CSV matching compares raw non-empty data lines exactly; it does not normalize CSV quoting, delimiters, whitespace or fuzzy matches.
- Financial outputs are arithmetic estimates, not accounting, tax or investment advice.
- Gumroad product pages and checkout are external services and follow Gumroad's own behavior.

## Distribution extension
The repository's original Telegram-keyboard direction is preserved as a follow-on integration. This PR ships the browser tools and tagged Gumroad handoffs only; it does not add a Telegram bot, bot token, or shared `tools.json` catalog yet.

## Deployment
Target URL: https://zopair.github.io/free-tools-hub/

A GitHub Actions Pages workflow is included. GitHub Pages must be enabled for this repository with **GitHub Actions** as the publishing source before the first successful deployment.

## Proof of Concept & Enterprise Customization Readiness
**Status:** MVP / proof of concept. The static site and four browser utilities are implemented. Acquisition effectiveness, search visibility and sales conversion are not yet demonstrated.

**Validation plan:** connect Google Search Console if available, distribute tagged links in relevant communities, then compare search impressions, qualified visits and Gumroad product views. No traffic or conversion result is claimed.

## Changelog
- 2026-12-25: Added Arabic-first customer path, English toggle, four free utilities, product handoffs, tests and Pages workflow.

## Intellectual Property & Authorship
© 2026 **ALY HUSSEIN ZOPAIR (علي حسين زبير ALY HUSSEIN ZOPAIR)**. All rights reserved unless a separate license is provided. Third-party product names and trademarks remain with their respective owners.
