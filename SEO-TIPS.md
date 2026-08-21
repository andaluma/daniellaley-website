# SEO — what's already done, and what to do next

## Already built into the site

- Unique, hand-written title and meta description on every page (not
  templated boilerplate).
- Open Graph + Twitter Card tags, so links shared on social media or
  WhatsApp show a proper preview card.
- Structured data (JSON-LD): a `Person` profile for Daniella on every
  page, `FAQPage` markup on the FAQ (Google can show these as expandable
  results directly in search), `BreadcrumbList` on every project page,
  and `CreativeWork` markup per project.
- `sitemap.xml` and `robots.txt`, so search engines can find and crawl
  every page.
- Every image compressed to WebP and resized for the web — the source
  files were 55MB combined; the live site loads under 2MB. Page speed
  is itself a ranking factor, and Cloudflare's global network keeps it
  fast everywhere.
- Semantic, accessible HTML — one clear `<h1>` per page, real `<nav>`
  and `<footer>` landmarks, meaningful image `alt` text throughout
  (not just filenames).
- Clean URLs (`/work/silvestra/`, not `/work.html?id=5`).

That covers the technical side. The next gains come from content and
links — things no amount of code fixes.

## Do these once, early

1. **Search Console + Bing Webmaster Tools.** Verify the domain (easy —
   Cloudflare can add the verification DNS record for you in a click)
   and submit `https://daniellaley.com/sitemap.xml`. This is what
   actually gets the site into Google's index quickly, rather than
   waiting to be discovered.
2. **Link to it from everywhere it's already legitimate to:**
   - Instagram and LinkedIn bio link
   - Upwork profile (there's already a "Portfolio Dani Upwork" deck in
     Canva — worth a link back to the live site)
   - `vivebonitoblog.com` and `andaluma.com` (the footer here already
     links back to Andaluma — a link the other direction helps both
     sites)
   - Behance / Dribbble, if she sets up profiles there — design
     directories are some of the highest-value backlinks for a
     portfolio site specifically, and often send real traffic too.
3. **Consider an Awwwards or design-showcase submission** once the site
   feels finished — a good backlink and occasional traffic if selected.

## Do this ongoing

- **Written content beats image-only portfolios for SEO.** Search
  engines can't "see" the beautiful photography — they read text. The
  case studies here already have real paragraphs, which is exactly the
  right direction. Over time, adding a short "notes" or journal-style
  post now and then (a launch story, a lesson from a project, a peek at
  process) gives Google more to index and gives her something concrete
  to share on Instagram/LinkedIn that links back to the site.
- **Target realistic search phrases**, not "graphic designer" (way too
  competitive). Phrases like "editorial planner designer," "guided
  journal design," "stationery product designer portfolio," or
  "planner design freelancer" have far less competition and match what
  she actually does — the FAQ and case study copy already lean this
  way naturally.
- **Keep compressing images before adding new ones.** If new project
  photos get added directly rather than through this process, ask
  Claude to optimize them first (or reuse `optimize_images.py` in this
  project as a template) — a handful of unoptimized 4–20MB photos will
  undo a lot of the current speed advantage.
- **Testimonials, once there are a few.** A couple of short client
  quotes on relevant project pages (with `Review` schema) help both
  conversion and engagement signals. Not urgent for launch.
- **Recheck Core Web Vitals after launch** at
  [pagespeed.web.dev](https://pagespeed.web.dev) — should score well
  out of the gate given the image budget, but worth a look once real
  traffic and fonts are loading from a live domain.

None of this needs to happen before launch — the technical foundation
is solid. This is the "next three months" list, roughly in order of
effort-to-payoff.
