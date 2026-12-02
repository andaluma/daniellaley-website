# daniellaley.com

Daniella Ley Suazo's portfolio website — a plain, fast static site
(no framework) plus one small Cloudflare Worker for the contact form.
Built to deploy on Cloudflare Workers, on the `daniellaley.com` domain
already on the Andaluma Cloudflare account.

**→ First time deploying this? Start with `LAUNCH.md`.**
**→ SEO — what's built in and what to do next: `SEO-TIPS.md`.**

## Structure

```
public/              the actual website (HTML/CSS/JS/images) — served as-is
worker/index.js       Cloudflare Worker: serves public/, handles POST /api/contact
build.py              regenerates public/*.html from the content + templates below
optimize_images.py    resizes/compresses source photos from the Portfolio Dani
                       Drive folder into public/images/ (WebP)
gen_assets.py          generates favicon / apple-touch-icon / default OG image
wrangler.jsonc         Cloudflare deploy config (domain routes, assets, email binding)
```

## Editing content

All page copy lives in `build.py` as plain Python strings/data (search
for the text you want to change, or the `WORK` list near the top for
project case studies). After editing:

```
python3 build.py      # regenerates public/*.html
npx wrangler deploy    # ships it
```

Editing `public/*.html` directly also works for a one-off tweak, but
running `build.py` again will overwrite those files — for anything
you want to keep, edit `build.py` instead.

## Adding a new project / case study

Add an entry to the `WORK` list in `build.py` (copy an existing one as
a template — `slug`, `title`, `desc`, `roles`, `images`, etc.), drop the
optimized images in `public/images/work/<slug>/`, then rebuild and
redeploy.

## Local preview

```
python3 -m http.server 8080 --directory public
```

then open `http://localhost:8080`. (This previews the static pages
only — the `/api/contact` endpoint needs the actual Worker, which only
runs once deployed or via `npx wrangler dev`.)

## Book link (Dec 2026)

The home page shows two "doors" at the top: the book *Una maleta llena de
diciembre* (https://unamaleta.daniellaley.com, its own site in
`andaluma/andaluma-sites`) and this portfolio. They are added by the Worker
(`CHOOSER` in `worker/index.js`, via HTMLRewriter; `run_worker_first: ["/"]` so the
Worker sees the home page). `/maleta` is a short link that redirects to the
book site. Pushing to `main` deploys through Cloudflare Workers Builds.
