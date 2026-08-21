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

  if (!env.EMAIL) {
    // Email Service binding not configured yet — see LAUNCH.md
    return json({ ok: false, error: "email_not_configured" }, 503);
  }

  try {
    await env.EMAIL.send({
      to: TO_EMAIL,
      from: FROM_EMAIL,
      subject: `New message from ${name} (via daniellaley.com)`,
      reply_to: email,
      html: `<p><strong>Name:</strong> ${safeName}</p>
<p><strong>Email:</strong> ${safeEmail}</p>
<p><strong>Message:</strong></p>
<p>${safeMessage}</p>`,
      text: `Name: ${name}\nEmail: ${email}\n\n${message}`,
    });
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
    return env.ASSETS.fetch(request);
  },
};
