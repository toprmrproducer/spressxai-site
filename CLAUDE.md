# SpressXAI makeover
<!-- ## read 2026-12-05 codex: Maintainer guide and asset integration. -->

Run `python3 -m http.server 4186 --bind 127.0.0.1 --directory public` from this folder. The public directory is the deployable web root. The preview uses the official public brand assets and links to the live site for deeper offerings. It is marked noindex until approved.

Place optimized WebP art in public/art and list filenames by slot in art/catalog.js. SX-001 is the hero, through SX-007 for the closing call to action. For substitute concepts, use an entry such as `hero: { file: "SX-021.webp", alt: "Description of the selected artwork" }`. Omitted or failed assets retain the temporary illustrations. Production integration should preserve the existing routes and set security headers at the host level.

The service ledger adapts the [21st.dev Editorial service list](https://21st.dev/@ibrandify/components/editorial-service-list) into native disclosures.

## Update 2026-12-06 (Claude)
- Art: public/art/SX-001..007.webp fill the seven slots (catalog.js). public/art/gallery holds 640px previews of all 200 Muse images; gallery.html lists them (disallowed in robots).
- Fonts: Clozely set only, in public/fonts (Alumni Sans, Jersey 10, Anton) plus Instrument Serif in public/brand.
- Site generator: tools/build_site.py builds index.html, 200 posts in public/blog (100 industry guides from posts_a/posts_b, 100 city and query pages from data_new.py), blog index, location hubs, sitemap.xml, robots.txt. Every post gets one unique Muse image (public/art/posts, thumbs in art/gallery, list in tools/images.json). Run `SITE_BASE=https://spressxai.com python3 tools/build_site.py` for the final domain. Never hand-edit generated HTML.
- Design: cofounder.co-style full-bleed pixel-art scenes, glass pill nav, one stylesheet public/site.css.
- Deploy: GitHub Pages from main, public/ published by .github/workflows/pages.yml. Repo toprmrproducer/spressxai-site.
- originals/: the 200 full-resolution Muse PNGs (not published to Pages; site uses compressed webp in public/art).
