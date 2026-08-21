# daniellaley.com — project brief for Claude Code

You're picking this project up from a Cowork (cloud sandbox) session that
built the whole site but hit a hard platform wall trying to ship it: that
sandbox's network is allowlisted to a handful of hosts (npm, PyPI, GitHub
reads) and blocks all GitHub writes and all Cloudflare API traffic. None
of that applies here — you're running locally with real network access,
so **just do the remaining steps directly** (git push, `wrangler login`,
`wrangler deploy`) rather than asking the user to run commands. That's
the whole reason this moved to Claude Code.

## Who this is for

- **Daniella Ley Suazo** — graphic & editorial designer (journals,
  planners, guided workbooks, stationery), André's wife. This is her
  portfolio site.
- **André** — the user you're talking to. Runs the Andaluma family
  holding (andaluma.com) with Daniella; email on file:
  hola@vivebonitoblog.com.
- Contact info already wired into the site: **hola@daniellaley.com**
  (email + contact form) and **WhatsApp +31 6 17262128** (floating
  button, `wa.me/31617262128`).

## What's already true about the environment

- **Domain**: `daniellaley.com` is already registered and on André's
  Cloudflare account (same account as `andaluma-worker`, `andalumaweb`,
  `vaetestament`/`vaetestament-app`/`vaetestament-worker` — don't
  collide with those Worker names).
- **GitHub repo**: `https://github.com/andaluma/daniellaley-website`
  already exists (created by André), currently containing only the
  default auto-generated README. It is NOT yet connected to Cloudflare.
- **Source assets** (Daniella's Canva exports, her portfolio PDF, and
  her "Portfolio Website Content Brief.pdf" which defines her voice/tone
  — worth rereading if you're touching copy) live in her Google Drive,
  connected in the original session at `Portfolio Dani`. If that folder
  isn't accessible from here, ask André — it's the same Drive folder,
  now also containing a `Website/` subfolder with this project's zip.

## Current status: v1 built, not yet deployed

Everything in this folder is a finished, verified first version:
6 project case studies (Wonder & Wander, Seasonal Alignment, Great Year,
Mi Nuevo Yo, Silvestra, Traveling Village), Home, About, FAQ, Contact —
copy written from Daniella's own content brief and portfolio deck, warm
editorial design (deliberately not the generic AI-site look), SEO
(meta/OG/JSON-LD/sitemap), all images optimized to WebP. It was
screenshot-tested at desktop/mobile and every internal link/image was
crawled and verified to return 200. See `README.md` for the file
structure and `SEO-TIPS.md` for ongoing SEO recommendations already
handed to André.

**What's missing is purely deployment** — nothing in the site itself
needs redoing unless André asks for changes.

## Your job

1. **Push this project to the existing repo.**
   ```
   git clone https://github.com/andaluma/daniellaley-website.git /tmp/dlw
   cp -a ./. /tmp/dlw/   # (excluding .git — don't overwrite it)
   cd /tmp/dlw
   git add -A
   git commit -m "Initial site build"
   git push
   ```
   (Adjust as needed if you're running Claude Code *inside* a clone of
   that repo already — then it's just a normal add/commit/push.)

2. **Deploy it.** Simplest path, since you have real local network
   access: run `npx wrangler login` (opens a browser for André to
   approve — ask him to do that click) and then `npx wrangler deploy`
   from the project root. `wrangler.jsonc` already points
   `daniellaley.com` and `www.daniellaley.com` at this Worker as custom
   domains, so this one command should take it fully live.

3. **Optional but nice:** also connect the GitHub repo to Cloudflare
   Workers Builds (dashboard → Workers & Pages → the `daniellaley`
   Worker → Settings → Builds → Connect) so that future pushes
   auto-deploy even without re-running wrangler. Not required if you
   (Claude Code) are simply going to run `wrangler deploy` yourself
   whenever something changes — either approach satisfies "André
   shouldn't have to do this manually."

4. **Turn on the contact form.** It needs Cloudflare Email Service
   enabled on the `daniellaley.com` zone — this is a dashboard-only
   toggle (Email → Email Routing/Email Service → Enable), ask André to
   click it once, then redeploy so the Worker picks up the `EMAIL`
   binding. Full detail in `LAUNCH.md`.

5. **Tell André it's live** and what, if anything, still needs his
   input (the Email Service click is the main one).

## Making future changes

Page copy lives in `build.py` (plain Python string templates, not a
framework — search for the text to change). After editing:
```
python3 build.py      # regenerates public/*.html
npx wrangler deploy    # ships it
```
New project photos from Daniella's Canva/Drive folder: optimize with
`optimize_images.py` as a template, drop into `public/images/work/<slug>/`,
add an entry to the `WORK` list in `build.py`, rebuild, deploy.

## Design intent (keep this if extending the site)

Warm editorial look matching Daniella's actual portfolio deck — cream
(#F5F0E7) + charcoal ink, terracotta/sage accents, Fraunces (headings) +
Work Sans (body) + Caveat (script accent for project titles, echoing the
handwritten titles in her deck). Deliberately avoid the generic
"AI-built site" look — no Inter+indigo-gradient+icon-card-grid template
patterns.
