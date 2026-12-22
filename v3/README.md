# MICA Digital V3 preview

V3 is an independent, noindex preview. Its HTML, stylesheet, script and mark are local to this directory. Production pages use their own assets at the repository root.

## Studio pages

Services, pricing, FAQs, project overviews, accessibility information and the contact form are available in both versions. The older interface gallery remains at /v2/#design-studies. Its optional 3D viewer loads on request.

## Contact verification

The form posts to FormSubmit for projects@micadigital.ca and retains the honeypot, default CAPTCHA, privacy notice, confirmation page and email fallback. The owner must complete any activation email and verify receipt of a labelled test in the business inbox, including spam. A confirmation page alone cannot establish delivery.

## Publishing

Promote verified preview changes to the corresponding root files, updating canonical URLs, robots directives and the sitemap. Check the public pages and GitHub Pages build after pushing to main.

## Stylesheet caching

After changing the stylesheet, update the `?v=` value in HTML references to its new SHA-256 prefix. Update the root and preview references independently when promoting.
