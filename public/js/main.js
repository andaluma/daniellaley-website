// Contact form -> Worker endpoint
(function () {
  var form = document.getElementById('contactForm');
  if (!form) return;
  form.addEventListener('submit', async function (e) {
    e.preventDefault();
    var status = document.getElementById('formStatus');
    var btn = form.querySelector('button[type="submit"]');
    var data = Object.fromEntries(new FormData(form).entries());
    if (data.company) { return; } // honeypot tripped, silently drop
    btn.disabled = true; btn.textContent = 'Sending…';
    status.className = 'form-status'; status.textContent = '';
    try {
      var res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      });
      if (!res.ok) throw new Error('bad response');
      status.className = 'form-status ok';
      status.textContent = "Thanks — that's on its way. I'll get back to you soon.";
      form.reset();
    } catch (err) {
      status.className = 'form-status err';
      status.textContent = "That didn't send. Please try again, or email hola@daniellaley.com directly.";
    } finally {
      btn.disabled = false; btn.textContent = 'Send message';
    }
  });
})();
