# MICA Digital audit status

This tracks the 40 recommendations from the November 2026 production audit against the current production site and independent V3 preview. Earlier versions remain available for reference.

## Verification

On December 22, 2026, PageSpeed Insights reported the following lab results for the production homepage using Lighthouse 13.9.0.

| Metric | Mobile | Desktop |
| --- | --- | --- |
| Performance | 100 | 100 |
| Accessibility | 100 | 100 |
| Best Practices | 100 | 100 |
| SEO | 100 | 100 |
| Largest Contentful Paint | 0.9 s | 0.2 s |
| Total Blocking Time | 0 ms | 0 ms |
| Cumulative Layout Shift | 0 | 0 |

The desktop report showed 17 KiB total network payload. These are lab results from one report, and results can vary. PageSpeed Insights showed no real-user data. [Mobile report](https://pagespeed.web.dev/analysis/https-micadigital-ca/08fxrfdl1zkh1xu4xdb2qm?form_factor=mobile) and [desktop report](https://pagespeed.web.dev/analysis/https-micadigital-ca/08fxrfdl1zkh1xu4xdb2qm?form_factor=desktop).

The on-demand [responsive checker](https://micadigital.ca/tests/responsive.html) tested both versions at 320, 390, 768, 1024 and 1440 pixels. It checks the homepage, services, work, contact and accessibility pages. No horizontal overflow appeared in these checks. Native service expansion and mobile menu opening and closing were exercised. Solid-background text sampling found no contrast failures in the tested pages. Gradients, images, hidden content and full assistive-technology behavior need separate review.

Run the dependency-free repository check from the root with `python3 tests/test_site.py`. It checks page structure, internal references, contact destinations and the homepage's 60 KiB uncompressed asset budget. Browser keyboard checks covered service notes, FAQ controls and visible focus. Production and V3 were checked in the browser after publishing.

## Recommendations

| Audit item | Status | Current approach |
| --- | --- | --- |
| 01 · Consolidation | Complete | Production is at the root and V3 is independently maintained and noindexed. |
| 02 · Live project embeds | Complete | Custom SVG artwork replaces automatic external previews. Project links remain available. |
| 03 · 3D loading | Partial | The V2 archive loads its optional viewer on request. Older archived versions retain their original behavior. |
| 04 · Hero image | Complete | Real text and responsive SVG mineral artwork replace the social image hero. |
| 05 · Inquiry form | Owner | FormSubmit configuration, privacy notice, honeypot, confirmation and email fallback are in place. Activation and inbox receipt remain unconfirmed. |
| 06 · Social proof | Owner | Add genuine, permissioned testimonials or outcomes when available. No results or endorsements were invented. |
| 07 · Funnel analytics | Owner | No tracker was installed. Choose a provider and privacy approach before collecting events. |
| 08 · Visible heading | Complete | The homepage headline is live HTML text. |
| 09 · Breadcrumbs | Complete | Subpages include breadcrumb navigation and matching structured data. |
| 10 · Service links | Complete | Service detail pages link to related services and pricing. |
| 11 · Not-found page | Complete | A custom 404 offers links back to the site and contact. |
| 12 · Fonts | Complete | The current design uses system fonts without third-party font requests. |
| 13 · CSS size | Partial | Production and V3 use a shared-design, standalone stylesheet. Legacy archives retain their older styles. |
| 14 · Image formats | Partial | The new design uses SVG illustrations. Archived pages retain some older images. |
| 15 · Caching | Partial | Stylesheet references carry content versions. GitHub Pages controls response cache headers. |
| 16 · Sticky mobile action | Deferred | The responsive navigation and page CTAs remain available without a persistent overlay. |
| 17 · Visible value | Complete | Studio commitments are visible without opening disclosures. |
| 18 · Unfinished projects | Complete | Selected work distinguishes websites from the EZ-TV concept and prototype. |
| 19 · Touch targets | Partial | Navigation, summaries and prominent actions have larger targets. Inline text links remain in context. |
| 20 · Contrast | Partial | Solid backgrounds were sampled in the browser and Lighthouse passed. Gradients and imagery require visual review. |
| 21 · ARIA roles | Complete | Current pages use native controls and labelled navigation. Archive roles remain largely unchanged. |
| 22 · Motion | Complete | Current styles respect reduced-motion preferences. |
| 23 · Headings | Complete | Current pages were checked for one H1 and a main landmark. |
| 24 · Interactive studies | Partial | Current service and project disclosures were tested by keyboard. The complete legacy study interactions need further manual review. |
| 25 · Pricing | Complete | Services and contact link to published indicative pricing and deliverables. |
| 26 · FAQ | Complete | Visible FAQ answers cover scope, price, timing, ownership and support, with matching structured data. |
| 27 · Phone and hours | Owner | Publish contact details and hours only if the studio chooses to provide them. |
| 28 · Sitemap | Complete | The sitemap lists production pages and current modification dates. |
| 29 · Business profile | Owner | A business profile and review collection require owner decisions and verification. |
| 30 · Local landing pages | Deferred | The current site identifies Ottawa and Canadian service coverage. Add distinct local content when available. |
| 31 · Articles | Deferred | Publish original, reviewed articles when material is ready. |
| 32 · Minification | Deferred | The current site uses small dependency-free assets. A build step can be reconsidered if needed. |
| 33 · Work page | Complete | The work index and individual project overviews are available. |
| 34 · Timelines | Partial | The FAQ explains what determines timing. Confirm a schedule for each project. |
| 35 · Scroll effects | Complete | Current content is visible without scroll-reveal scripting. |
| 36 · Interface gallery | Complete | The interface studies remain at the V2 archive. |
| 37 · Accessibility statement | Complete | The statement describes current practices, limits and a feedback address. |
| 38 · Performance checks | Partial | Lighthouse was run manually. The repository check enforces an asset budget. Automated Lighthouse CI is not configured. |
| 39 · Newsletter | Deferred | No subscription service was added. |
| 40 · DIY comparison | Deferred | The service and pricing pages describe the studio's scope. A comparison can be added if useful. |
