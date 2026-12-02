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
    <img src="data:image/webp;base64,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" alt="Una maleta llena de diciembre" width="92" height="123">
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
    // Short links for the book: one per channel, so visits show where people came from.
    const SHORT = {
      maleta: "daniellaley&utm_medium=shortlink",
      ig: "unamaletallena&utm_medium=instagram",
      vb: "vivebonitoblog&utm_medium=instagram",
      dl: "daniellaley-ig&utm_medium=instagram",
      academy: "vivebonitoacademy&utm_medium=instagram",
      mail: "brevo&utm_medium=email",
    };
    const short = url.pathname.replace(/^\/|\/$/g, "");
    if (SHORT[short]) return Response.redirect(BOOK_URL + "?utm_source=" + SHORT[short], 302);

    const res = await env.ASSETS.fetch(request);
    if (url.pathname === "/" && (res.headers.get("content-type") || "").includes("text/html")) {
      return new HTMLRewriter()
        .on("main#main", { element(el) { el.prepend(CHOOSER, { html: true }); } })
        .transform(res);
    }
    return res;
  },
};
