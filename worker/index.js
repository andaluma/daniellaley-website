/**
 * daniellaley.com — Worker
 * Serves the static site (via the `assets` binding) and handles the
 * contact form at POST /api/contact by emailing hola@daniellaley.com
 * through Cloudflare's native Email Service send binding.
 *
 * See /LAUNCH.md in the project root for the one-time setup steps
 * (enabling Email Service + verifying the sending address) that this
 * relies on. Until that's done, submissions will fail gracefully and
 * the contact page still shows the direct email + WhatsApp link.
 */

const TO_EMAIL = "hola@daniellaley.com";

// The book site. /maleta is the short link printed in the book and at events.
const BOOK_URL = "https://unamaleta.daniellaley.com/";

// "Two doors" at the top of the home page: the book or the design work.
// Injected here (not in build.py/public) so it could ship without re-uploading
// assets; move it into build.py the next time the site is rebuilt.
const CHOOSER = `
<style>
.doors{max-width:var(--maxw,1180px);margin:0 auto;padding:28px var(--pad,24px) 8px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.door{display:flex;gap:22px;align-items:center;border-radius:18px;padding:22px 24px;text-decoration:none;color:inherit;border:1px solid var(--line,#DCD1B8);transition:transform .2s,box-shadow .2s}
.door:hover{transform:translateY(-3px);box-shadow:0 12px 28px rgba(43,38,32,.12)}
.door-book{background:#1f4a42;color:#f6ecdd;border-color:#1f4a42}
.door-work{background:var(--paper-card,#FBF8F2)}
.door img{width:92px;flex:none;border-radius:4px 8px 8px 4px;box-shadow:0 8px 18px rgba(0,0,0,.3);transform:rotate(-3deg)}
.door .tag{font:600 .75rem var(--sans,sans-serif);letter-spacing:.12em;text-transform:uppercase;opacity:.8;margin:0 0 6px}
.door h2{font-family:var(--serif,serif);font-size:1.45rem;line-height:1.15;margin:0 0 6px;color:inherit}
.door p{margin:0 0 10px;font-size:.98rem;opacity:.9}
.door .go{font-weight:600;color:#e2a530}
.door-work .go{color:var(--terracotta,#B15E3B)}
.door-work .mark{flex:none;width:92px;height:122px;border-radius:6px;background:var(--paper-deep,#EBE2D0);display:grid;place-items:center;font:2.6rem var(--script,cursive);color:var(--terracotta,#B15E3B);transform:rotate(2deg)}
@media (max-width:760px){.doors{grid-template-columns:1fr}.door img,.door-work .mark{width:70px;height:auto}.door-work .mark{height:93px}}
</style>
<section class="doors" aria-label="Elige / Choose">
  <a class="door door-book" href="${BOOK_URL}">
    <img src="${BOOK_URL}img/portada.webp" alt="Una maleta llena de diciembre" width="92" height="123">
    <div><p class="tag">Nuevo libro ilustrado</p><h2>Una maleta llena de diciembre</h2>
    <p>Historias de una Navidad peruana para leer juntos.</p><span class="go">Ver el libro →</span></div>
  </a>
  <a class="door door-work" href="/work/">
    <span class="mark" aria-hidden="true">DL</span>
    <div><p class="tag">Portfolio</p><h2>Graphic &amp; editorial design</h2>
    <p>Journals, planners, guided workbooks and stationery.</p><span class="go">See my work →</span></div>
  </a>
</section>`;
const FROM_EMAIL = "website@daniellaley.com"; // must be a verified sender on the zone

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

function escapeHtml(str) {
  return String(str).replace(/[&<>"']/g, (c) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  }[c]));
}

async function handleContact(request, env) {
  let body;
  try {
    body = await request.json();
  } catch {
    return json({ ok: false, error: "invalid_json" }, 400);
  }

  const { name, email, message, company } = body || {};

  // honeypot: bots fill hidden fields, humans don't
  if (company) return json({ ok: true }); // pretend success, drop silently

  if (!name || !email || !message) {
    return json({ ok: false, error: "missing_fields" }, 400);
  }
  const emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (typeof email !== "string" || !emailRe.test(email) || String(message).length > 5000) {
    return json({ ok: false, error: "invalid_fields" }, 400);
  }

  const safeName = escapeHtml(name).slice(0, 200);
  const safeEmail = escapeHtml(email).slice(0, 200);
  const safeMessage = escapeHtml(message).slice(0, 5000).replace(/\n/g, "<br>");

  if (!env.RESEND_API_KEY) {
    // Secret not set yet — see LAUNCH.md
    return json({ ok: false, error: "email_not_configured" }, 503);
  }

  try {
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: {
        authorization: `Bearer ${env.RESEND_API_KEY}`,
        "content-type": "application/json",
      },
      body: JSON.stringify({
        from: `daniellaley.com <${FROM_EMAIL}>`,
        to: [TO_EMAIL],
        reply_to: email,
        subject: `New message from ${name} (via daniellaley.com)`,
        html: `<p><strong>Name:</strong> ${safeName}</p>
<p><strong>Email:</strong> ${safeEmail}</p>
<p><strong>Message:</strong></p>
<p>${safeMessage}</p>`,
        text: `Name: ${name}
Email: ${email}

${message}`,
      }),
    });

    if (!res.ok) {
      console.log("resend error", res.status, await res.text());
      return json({ ok: false, error: "send_failed" }, 502);
    }
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: "send_failed" }, 502);
  }
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    if (url.pathname === "/api/contact" && request.method === "POST") {
      return handleContact(request, env);
    }

    // everything else: serve the static site
    if (url.pathname === "/maleta" || url.pathname === "/maleta/") {
      return Response.redirect(BOOK_URL + "?utm_source=daniellaley&utm_medium=shortlink" , 302);
    }

    const res = await env.ASSETS.fetch(request);
    if (url.pathname === "/" && (res.headers.get("content-type") || "").includes("text/html")) {
      return new HTMLRewriter()
        .on("main#main", { element(el) { el.prepend(CHOOSER, { html: true }); } })
        .transform(res);
    }
    return res;
  },
};
