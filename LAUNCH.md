# Launching daniellaley.com

> **Using Claude Code?** Open this project folder in Claude Code and it
> will read `CLAUDE.md` automatically — that's the up-to-date plan
> (Claude Code can push to GitHub and run `wrangler deploy` directly
> from your machine, unlike the cloud sandbox this was originally built
> in). Everything below is the manual, do-it-yourself version for
> reference.

This is a plain, static website plus one small Cloudflare Worker (for the
contact form). No monthly hosting fee — Cloudflare Workers has a generous
free tier that easily covers a portfolio site.

We're setting this up the "no more manual steps" way: this project lives
in a GitHub repo, connected to Cloudflare's **Workers Builds**. From then
on, whenever a commit is pushed to the repo, Cloudflare automatically
builds and deploys the site — no terminal commands, no `wrangler deploy`,
ever again. Claude can push those commits directly once it holds a
narrow, repo-scoped GitHub token (see below) — that's the whole point of
doing this setup once.

## One-time setup

### 1. Create the GitHub repo

Create a new repository (private is fine) — e.g. `daniellaley-website`.
Leave it empty (no README/gitignore) so there's nothing to conflict with.

### 2. Create a token scoped to just that repo

GitHub → **Settings** → **Developer settings** → **Personal access
tokens** → **Fine-grained tokens** → **Generate new token**.

- **Repository access:** "Only select repositories" → pick the new repo
  only. (This is what keeps the token narrow — it can't touch any other
  repo on your account.)
- **Permissions:** Repository permissions → **Contents: Read and write**
  (that's the only permission needed to push code).
- **Expiration:** whatever you're comfortable with — a new token is easy
  to issue later if it lapses.

Copy the token value and send it to Claude along with the repo URL
(e.g. `https://github.com/yourname/daniellaley-website`). Claude will
push the current project to it.

### 3. Connect the repo to Cloudflare (one click, one time)

Cloudflare dashboard → **Workers & Pages** → **Create** → **Import a
Git repository** → connect your GitHub account if not already connected
→ select the repo. Cloudflare will detect `wrangler.jsonc` automatically
and offer sensible defaults — accept them and click **Deploy**.

That single deploy also creates the Custom Domain binding for
`daniellaley.com` and `www.daniellaley.com` automatically, since
`wrangler.jsonc` already lists them as routes and the domain is already
on this Cloudflare account.

**From this point on:** any code change pushed to the repo's main branch
— by Claude or by you — deploys automatically within a minute or two.
Visit **https://daniellaley.com** to see it live.

## Turn on the contact form

The form is already wired up in the code, but sending real email needs
one more thing switched on: Cloudflare's **Email Service**. This part
is a dashboard toggle, not something that ships through the repo.

1. Cloudflare dashboard → select the `daniellaley.com` zone → **Email**
   in the left sidebar → **Email Routing** (or **Email Service**,
   depending on what's shown) → **Enable**.
2. Follow the prompts — it may ask to add a couple of DNS records
   (Cloudflare adds these for you automatically since it's already your
   DNS host).
3. Push any small commit (or ask Claude to) so Workers Builds redeploys
   and the Worker picks up the `EMAIL` binding.
4. Test it: go to daniellaley.com/contact/ and send yourself a test
   message.

**If that doesn't work smoothly**, the most common fallback is
[Resend](https://resend.com) (free tier, ~10 minutes to set up, well
documented) — swap `worker/index.js`'s email-sending block for Resend's
API following
[Cloudflare's Resend tutorial](https://developers.cloudflare.com/workers/tutorials/send-emails-with-resend/).
Either way, the form always has a safety net: the contact page also
lists the direct email and WhatsApp number, so nothing is ever a dead
end even before this step is done.

## Making changes later

Just ask Claude — send the new copy, images, or a note about what to
change. Claude edits `build.py` (the page content) or the images,
regenerates `public/`, commits, and pushes — Cloudflare takes it from
there automatically.

### Bringing in new work from Canva

When Daniella exports new product photos or mockups from Canva, save
them into the `Portfolio Dani` Drive folder as usual and mention it to
Claude — it'll optimize them, add them to the right project page, and
push the update.

---

## Appendix: deploying by hand instead

If you'd rather not set up the GitHub connection (or want a way to
deploy without Claude), the direct route still works — this is what a
solo `npx wrangler deploy` looks like, run from this project folder
with Node.js installed:

```
npm install
npx wrangler login      # opens a browser to log in to Cloudflare
npx wrangler deploy
```

This deploys immediately without touching GitHub. The two approaches
aren't exclusive — you can always deploy by hand even after the GitHub
connection exists; Cloudflare just uses whichever came in last.
