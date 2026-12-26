#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Static site generator for daniellaley.com.
Plain Python string templates -> plain HTML files in public/.
No build tooling required to host it (Cloudflare Workers serves the
public/ directory as static assets) but this script makes future edits
(new project, tweaked copy) fast to regenerate consistently.

Run: python3 build.py
"""
import os, re, json, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "public")
DOMAIN = "https://daniellaley.com"
SITE_NAME = "Daniella Ley Suazo"
TODAY = datetime.date.today().isoformat()

# ---------------------------------------------------------------- helpers

def write(path, html):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", path)

def head(title, description, path, og_image=None, jsonld=None, noindex=False):
    url = DOMAIN + path
    og_image = og_image or (DOMAIN + "/images/site/og-default.webp")
    robots = 'noindex,nofollow' if noindex else 'index,follow'
    jsonld_tags = ""
    for block in (jsonld or []):
        jsonld_tags += f'<script type="application/ld+json">{json.dumps(block, ensure_ascii=False)}</script>\n'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/images/site/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/images/site/apple-touch-icon.png">
<meta name="theme-color" content="#F5F0E7">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{og_image}">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Work+Sans:wght@300..700&family=Nothing+You+Could+Do&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
{jsonld_tags}</head>
"""

WHATSAPP_NUMBER = "31617262128"
EMAIL = "hola@daniellaley.com"

def nav(active):
    items = [("/work/", "Work"), ("/about/", "About"), ("/faq/", "FAQ"), ("/contact/", "Contact")]
    links = ""
    for href, label in items:
        cur = ' aria-current="page"' if href == active else ""
        links += f'<a href="{href}"{cur}>{label}</a>\n'
    return f"""<header class="site-header" id="siteHeader">
  <div class="container bar">
    <a href="/" class="wordmark">Daniella <span>Ley Suazo</span></a>
    <nav class="primary" aria-label="Primary">
      {links}
    </nav>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false" onclick="document.getElementById('siteHeader').classList.toggle('open')">
      <svg width="18" height="18" viewBox="0 0 18 18" fill="none"><path d="M2 4.5H16M2 9H16M2 13.5H16" stroke="#2B2620" stroke-width="1.4" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>
"""

def footer():
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="row">
      <div class="credit">© {datetime.date.today().year} Daniella Ley Suazo · <a href="https://andaluma.com" target="_blank" rel="noopener">Website by Andaluma ↗</a></div>
      <div class="flinks">
        <a href="/work/">Work</a>
        <a href="/about/">About</a>
        <a href="/faq/">FAQ</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener" aria-label="Message on WhatsApp">
  <svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16.02 3C9.4 3 4 8.4 4 15.02c0 2.36.66 4.56 1.8 6.44L4 29l7.72-1.76a12.9 12.9 0 0 0 4.3.74h.01c6.62 0 12.02-5.4 12.02-12.02C28.05 8.4 22.65 3 16.02 3Zm0 21.9h-.01a10.8 10.8 0 0 1-5.5-1.5l-.4-.24-4.58 1.04 1.06-4.48-.26-.46a10.83 10.83 0 0 1-1.68-5.8c0-5.98 4.87-10.85 10.88-10.85 2.9 0 5.63 1.14 7.68 3.19a10.78 10.78 0 0 1 3.18 7.67c0 5.98-4.87 10.85-10.87 10.85Zm5.97-8.13c-.33-.16-1.93-.95-2.23-1.06-.3-.11-.51-.16-.73.16-.22.33-.84 1.06-1.03 1.27-.19.22-.38.25-.7.08-.33-.16-1.37-.5-2.6-1.6-.96-.85-1.61-1.9-1.8-2.22-.19-.33-.02-.5.14-.67.14-.14.33-.38.49-.57.16-.19.22-.33.33-.55.11-.22.05-.41-.03-.57-.08-.16-.73-1.75-1-2.4-.26-.62-.53-.54-.73-.55h-.62c-.22 0-.57.08-.87.41-.3.33-1.14 1.11-1.14 2.71 0 1.6 1.17 3.14 1.33 3.36.16.22 2.3 3.5 5.58 4.9.78.34 1.39.54 1.87.69.78.25 1.5.21 2.06.13.63-.09 1.93-.79 2.2-1.55.27-.76.27-1.42.19-1.55-.08-.14-.3-.22-.62-.38Z"/></svg>
</a>
<script src="/js/main.js" defer></script>
</body>
</html>
"""

def person_jsonld():
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Daniella Ley Suazo",
        "url": DOMAIN + "/",
        "jobTitle": "Graphic & Editorial Designer",
        "description": "Graphic and editorial designer specializing in journals, planners, guided workbooks and stationery.",
        "image": DOMAIN + "/images/about/portrait.webp",
        "email": "mailto:" + EMAIL,
        "knowsAbout": ["Editorial design", "Journal design", "Planner design", "Stationery design", "Print production"],
        "affiliation": {
            "@type": "Organization",
            "name": "Andaluma",
            "url": "https://andaluma.com"
        }
    }

def breadcrumb_jsonld(items):
    # items: list of (name, path)
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": DOMAIN + p}
            for i, (name, p) in enumerate(items)
        ]
    }

PROCESS_FLOW = ["Research", "Concept", "Visual Direction", "Design System", "Layout", "Refinement"]

def process_strip():
    steps = '<span class="arrow">→</span>'.join(f'<span>{s}</span>' for s in PROCESS_FLOW)
    return f'<div class="process-flow eyebrow">{steps}</div>'

# ---------------------------------------------------------------- data

WORK = [
    dict(
        slug="una-maleta-llena-de-diciembre", num="01", title="Una maleta llena de diciembre",
        eyebrow="Portfolio · Author, Art Director &amp; Self-Publisher", tags=["Personal", "Bilingual", "Read-Aloud"],
        meta="My own illustrated children's book, from first idea to print, digital and Kindle",
        desc=("Twelve stories of a Peruvian Christmas, one for each night, to read aloud. I wrote it "
              "for my children, who know many Christmases but not so much mine. This time I was also "
              "the client, and I had one request: it couldn't be another book with a few "
              "illustrations dropped in."),
        roles=["Writing &amp; Concept", "Illustration Direction", "Editorial Design",
               "Print Production", "Self-Publishing"],
        cover="maleta-tapa", images=[("maleta-apertura", "Night 1, «El misterio del panetón»: opening spread"),
                                     ("maleta-tamales", "Night 7: the family making tamales")],
        # Long-form case study: text blocks, each followed by its images.
        # Image rows: one tuple = full width, two tuples = side by side.
        sections=[
            dict(images=[[("maleta-apertura", "Night 1, «El misterio del panetón»: opening spread"),
                          ("maleta-detalle-apertura", "detail of the panetón with a hand-shaped hole")]]),
            dict(heading="One night, three kinds of reading",
                 text=("Every night has a story, a fact and an activity to do together. The layout had to "
                       "separate them without breaking the mood, so whoever is reading aloud knows where the "
                       "story ends and the conversation starts. Facts and activities sit on what looks like a "
                       "loose stack of paper, with handwritten titles, so they feel like something you can "
                       "pick up and use."),
                 images=[[("maleta-historia-actividad", "the end of a story facing its fact and activity page")]]),
            dict(heading="Letting the story set the size",
                 text=("The twelve nights aren't the same length. I planned the 80 pages as a whole and gave "
                       "each illustration its size based on its weight in the story and what the page needed. "
                       "Some take a full page. Others sit quietly beside the text."),
                 images=[[("maleta-tamanos", "three spreads from Night 9 with illustrations of different sizes")],
                         [("maleta-tamales", "Night 7: the family making tamales"),
                          ("maleta-detalle-tamales", "detail of the tamales table")],
                         [("maleta-nacimiento", "Night 5: a nativity scene running across the spread")]]),
            dict(heading="The rest of the road",
                 text=("I directed the illustrations, made with AI tools, and took the book through print, "
                       "Kindle and an English edition, <i>A Suitcase Full of December</i>.")),
        ],
        links=[("Visit the book (Español)", "https://unamaleta.daniellaley.com/?utm_source=daniellaley&amp;utm_medium=portfolio"),
               ("English edition", "https://unamaleta.daniellaley.com/en?utm_source=daniellaley&amp;utm_medium=portfolio"),
               # Amazon still lists the formats on two pages; go back to one button once KDP merges them.
               ("Paperback on Amazon", "https://a.co/d/03by8Tnz"),
               ("Kindle &amp; hardcover on Amazon", "https://a.co/d/0dXbIebA")],
    ),
    dict(
        slug="orbit", num="02", title="Orbit",
        eyebrow="Portfolio · Ten-Year Journal", tags=["Celestial", "Graphic", "Keepsake"],
        meta="A ten-year birthday journal in navy cloth and two foils",
        desc=("Orbit is a journal you come back to every year for ten years. The client, a designer "
              "herself, arrived with a clear brief and a first idea for the cover. I built the visual "
              "system, drew the illustrations as vectors from scratch, and designed the book from cover "
              "to closing page."),
        roles=["Visual Identity", "Editorial Design", "Vector Illustration", "Cover Design",
               "Print Production"],
        cover="orbit-cover", images=[("orbit-full-circle", "the opening spread"), ("orbit-foil-1", "foil on cloth")],
        sections=[
            dict(images=[[("orbit-full-circle", "Full Circle, the opening spread of the decade")]]),
            dict(heading="Illustrations that start with the question",
                 text=("Each year has 32 prompts. I didn’t want drawings that only filled the space, so "
                       "the symbols come from what each prompt is asking. It took a few rounds to find the "
                       "style. Once we had it, it set the direction for everything else: the dividers that "
                       "run across two pages, the writing spaces, even the line in the footer."),
                 images=[[("orbit-prompts", "a prompt spread from Orbit One")],
                         [("orbit-detail-circle", "detail of the Full Circle illustration"),
                          ("orbit-detail-oval", "detail of an illustrated writing space with sun and moon")]]),
            dict(heading="From page to foil",
                 text=("The cover takes that same language to navy cloth with two foils, gold and blue. Foil "
                       "on cloth has its own rules. Lines had to be thicker, and the two colors needed space "
                       "between them so they wouldn’t overlap. I redrew the artwork around those limits. "
                       "When the sample book arrived, we made one last adjustment to the lines where the "
                       "foils met."),
                 images=[[("orbit-foil-1", "gold and blue foil on the navy cloth sample"),
                          ("orbit-foil-2", "the cloth cover sample seen at an angle")]]),
            dict(heading="Around the book",
                 text=("The same system carries over to the pieces that go with it: an invitation to your "
                       "first Orbit, and a guide for the Scribe, the person who asks the questions and "
                       "writes down the answers."),
                 images=[[("orbit-guide-invitation", "the Scribe’s guide and both sides of the invitation")]]),
        ],
        extra=("“It has been such a pleasure working with you! Seriously, you’re incredible! So easy to work "
               "with and so talented. It’s been wonderful […] I would love to work with you again!”"
               "<br><small>Skylark, Prodigal Sun</small>"),
    ),
    dict(
        slug="find-yourself-again", num="03", title="Find Yourself Again",
        eyebrow="Portfolio · Guided Workbook", tags=["Calm", "Editorial", "Reflective"],
        meta="A seven-day guided reflection, in print and fillable PDF",
        desc=("A seven-day guided reflection for Sage &amp; Science Collective. The client wanted it to "
              "feel closer to an independent wellness publication than a Canva template. The challenge "
              "was to keep it calm and still make you want to pick up a pen."),
        roles=["Visual Direction", "Editorial Design", "Cover Design", "Print &amp; Interactive PDF"],
        cover="fya-cover", images=[("fya-notice", "Day One"), ("fya-interactive", "the fillable PDF")],
        sections=[
            dict(heading="Pages that look like what they ask",
                 text=("A page that explains something shouldn’t look like one that asks you to stop and "
                       "think. I gave each type of content its own treatment, so you know where you are in "
                       "the week before you read a word. Some prompts have lines. Others have an open "
                       "frame."),
                 images=[[("fya-notice", "Day One: the reading page and its reflection page")]]),
            dict(heading="Type, sage and room to write",
                 text=("Olive sage carries the book. Most of the character comes from the type: changes in "
                       "weight, scale and italics. Full-color pages and photographs appear only at a few "
                       "points, as pauses. When some reflections felt tight, we added pages instead of "
                       "cutting questions."),
                 images=[[("fya-detail-notice", "detail of the typography on Day One"),
                          ("fya-detail-permission", "detail of a framed prompt")]]),
            dict(heading="On paper or on screen",
                 text=("There’s a version to print and write on, and a fillable one for people who’d "
                       "rather type their answers."),
                 images=[[("fya-interactive", "a page of the fillable PDF on a tablet")]]),
        ],
        extra=("“You’ve done a lovely job capturing the vision for Sage &amp; Science "
               "Collective.”<br><small>Reina, Sage &amp; Science Collective</small>"),
    ),
    dict(
        slug="wonder-and-wander", num="04", title="Wonder &amp; Wander",
        eyebrow="Portfolio · Nature Journal", tags=["Curious", "Keepsake", "Nature-Led"],
        meta="Keepsake nature journal for young explorers",
        desc=("A keepsake nature journal designed to help children document their outdoor "
              "adventures through drawing, writing and observation. Inspired by classic field "
              "journals, it combines original watercolor illustrations by the author, thoughtful "
              "editorial design, and open-ended prompts to foster curiosity, creativity and a "
              "deeper connection with nature."),
        extra=("More than designing individual pages, this project was about shaping an "
               "experience. Every layout was designed to let the watercolor illustrations "
               "breathe, guide the reader naturally, and create a journal that children would "
               "enjoy returning to after every adventure."),
        roles=["Editorial Design", "Layout System", "Printable Design", "Editorial Production"],
        cover="cover", images=[("zoom", "Interior spread, letting the illustrations breathe"),
                                 ("stickers", "Companion sticker sheet")],
    ),
    dict(
        slug="seasonal-alignment", num="05", title="Seasonal Alignment",
        eyebrow="Portfolio · Guided Journal", tags=["Intentional", "Refined", "Inviting"],
        meta="130+ page wellness planner, refined into one visual system",
        desc=("What started as a nearly finished 130+ page wellness planner became an exercise "
              "in finding the visual thread that could bring everything together. I refined the "
              "typography, spacing, color, illustrations and hierarchy to create more rhythm and "
              "personality, while keeping the experience calm, cohesive and functional."),
        extra=None,
        roles=["Creative Direction", "Editorial Design", "Print Design &amp; Production"],
        cover="cover", images=[("interior-1", "Monthly calendar spread"),
                                 ("interior-2", "Seasonal reflection pages")],
        before_after=("before", "after"),
    ),
    dict(
        slug="great-year", num="06", title="Great Year",
        eyebrow="Portfolio · Planner Collection", tags=["Fresh", "Joyful", "Intentional"],
        meta="Annual planner collection &amp; coordinating lifestyle goods",
        desc=("An annual planner collection designed to turn planning into a meaningful pause "
              "within everyday life. Each edition combined thoughtful layouts with a fresh visual "
              "identity, accompanied by coordinating paper goods and textile accessories that "
              "transformed it into a complete lifestyle collection."),
        extra=("Year after year, Great Year became the brand's best-selling collection, with "
               "customers eagerly anticipating each new edition. Beyond the planners themselves, "
               "the expanding range of coordinating accessories strengthened the collection's "
               "identity and encouraged customers to build a cohesive planning experience."),
        roles=["Concept Development", "Product Design", "Editorial Design", "Packaging", "E-commerce Experience"],
        cover="flatlay", images=[("agendas", "The annual edition lineup"),
                                   ("monthly", "Monthly spread, open")],
    ),
    dict(
        slug="mi-nuevo-yo", num="07", title="Mi Nuevo Yo",
        eyebrow="Portfolio · Wellness Journal", tags=["Soft", "Intentional", "Serene"],
        meta="A quiet, gradient-soft self-care journal",
        desc=("This wellness journal was created to encourage slow, intentional moments of "
              "self-care. The visual direction focused on a clean, feminine aesthetic, combining "
              "soft pastel gradients, delicate typography and generous white space to create a "
              "sense of calm. Every element was carefully crafted to turn everyday planning into "
              "a quiet moment of self-care."),
        extra=None,
        roles=["Concept Development", "Product Design", "Editorial Design"],
        cover="cover", images=[("interior", "Daily intention-setting spread")],
    ),
    dict(
        slug="silvestra", num="08", title="Silvestra",
        eyebrow="Portfolio · Stationery Collection", tags=["Delicate", "Natural", "Elegant"],
        meta="Wildflower-inspired stationery &amp; desk styling",
        desc=("The goal was to design a stationery collection inspired by the beauty of wild "
              "flowers and slower, more intentional living. Pieces that feel warm, feminine and "
              "enjoyable to use every day. Inspired by organic shapes, soft botanicals and muted "
              "natural tones."),
        extra=("Silvestra became one of the most well-received collections, quickly positioning "
               "itself as a signature line. From there, I expanded its visual world into a series "
               "of desk styling and workspace décor concepts, using my own space to create "
               "lifestyle photography and content that translated the collection into a complete "
               "atmosphere. This project reflects my approach to design: building cohesive visual "
               "identities that move naturally across products, interiors and storytelling."),
        roles=["Concept Development", "Product Design", "Editorial Design", "Packaging", "Photography &amp; Styling", "E-commerce Experience"],
        cover="launch", images=[("moodboard", "Where it started: the moodboard"),
                                  ("calendar", "Desk calendar, in use"),
                                  ("pouch", "Coordinating pouch")],
    ),
    dict(
        slug="traveling-village", num="09", title="Traveling Village",
        eyebrow="Portfolio · Travel Journal", tags=["Curious", "Nostalgic", "Adventurous"],
        meta="A visual companion for documenting journeys",
        desc=("This travel journal was designed as a visual companion for documenting journeys, "
              "memories and discoveries. The creative direction blends an editorial feel with "
              "nostalgic travel elements, combining curated typography, layered compositions and "
              "tactile details to evoke a sense of adventure. Every page was thoughtfully designed "
              "to inspire storytelling and preserve meaningful moments."),
        extra=None,
        roles=["Concept Development", "Product Design", "Editorial Design"],
        cover="cover", images=[("concept", "Destination spread, in development")],
    ),
]

FAQS = [
    ("What kind of projects do you take on?",
     "Mostly physical, paper-based products: journals, planners, guided workbooks, stationery, "
     "travel products and other editorial pieces people actually use and keep. I'm not the right "
     "fit for logo-only branding or app/web UI work; I think in pages, not screens."),
    ("What does your process actually look like?",
     "Research → concept → visual direction → design system → layout → refinement. I like "
     "understanding what a product is trying to make someone feel or do before I decide what it "
     "should look like. The visual decisions get a lot more interesting once that's clear."),
    ("Do you design the whole product, or just the layout?",
     "The whole thing, when it's useful to. I've designed products that also had to be "
     "manufactured, printed, packaged, sold and used, so I think about paper stock, binding, "
     "writing space and shelf presence as much as I think about typography and grids."),
    ("What software do you work in?",
     "Adobe InDesign for anything editorial, journal, planner or print. It's where I'm most at "
     "home. Illustrator and Photoshop alongside it, and Canva when a project calls for it. I also "
     "use AI tools to research, organize and speed up the repetitive parts, never to replace the "
     "actual design thinking."),
    ("Have you worked on anything at scale before?",
     "Yes. Before working independently, I co-founded and ran a stationery and planning company "
     "in Peru for about seven years. We built a community of more than 50,000 customers around "
     "our planners and journals, with physical retail locations alongside the online store. It's "
     "where I learned that a page has to survive contact with a real person, not just look good "
     "in a mockup."),
    ("Do you work with people remotely?",
     "All the time. My family and I live and work across time zones as a matter of course, so "
     "remote collaboration isn't a workaround for me, it's just how I work."),
    ("I have a half-finished product that needs a second pair of eyes. Is that something you do?",
     "Often, yes. The Seasonal Alignment case study on this site started exactly that way: a "
     "nearly finished 130-page planner that needed someone to find the visual thread holding it "
     "together. I like that kind of project."),
    ("How do we start?",
     "Send a note through the contact form, email, or WhatsApp with a bit about the project, "
     "what it is, roughly where it stands, and what kind of help you're after. I'll get back to "
     "you and we'll take it from there."),
]

# ---------------------------------------------------------------- page renderers

def work_row(item, show_desc=False):
    base = f'/images/work/{item["slug"]}'

    # The work list shows a small overlapping cluster of real photos rather
    # than one flat thumbnail: cover first, then up to two interior shots.
    # Projects that only have two images get a two-card cluster instead.
    names, seen = [], set()
    for n in [item["cover"]] + [img for img, _cap in item["images"]]:
        if n not in seen:
            seen.add(n)
            names.append(n)
        if len(names) == 3:
            break

    # Painted back to front so the cover ends up on top.
    layers = "".join(
        f'<img class="s{len(names) - i}" src="{base}/{n}.webp" alt="" loading="lazy">'
        for i, n in enumerate(reversed(names))
    )

    tags = " · ".join(item["tags"])
    desc_html = f'<p style="margin-top:10px;max-width:52ch">{item["desc"]}</p>' if show_desc else ""
    return f"""<a class="work-row" href="/work/{item['slug']}/">
  <span class="num">{item['num']}</span>
  <span class="title">{item['title']}</span>
  <span class="meta">{item['meta']}<span class="tags">{tags}</span>{desc_html}</span>
  <span class="thumb"><span class="stack st{len(names)}">{layers}</span></span>
</a>
"""

def render_home():
    path = "/"
    title = "Daniella Ley Suazo, Graphic &amp; Editorial Designer"
    desc = ("Daniella Ley Suazo is a graphic and editorial designer specializing in journals, "
            "planners, guided workbooks and stationery. Physical products people actually keep.")
    jsonld = [person_jsonld(), {
        "@context": "https://schema.org", "@type": "WebSite",
        "name": SITE_NAME, "url": DOMAIN + "/"
    }]
    work_rows = "".join(work_row(w) for w in WORK)
    html = head(title, desc, path, jsonld=jsonld) + "<body>"
    html += '<a class="skip-link" href="#main">Skip to content</a>'
    html += nav("/")
    html += """<main id="main">
<section class="hero">
  <div class="container">
    <p class="eyebrow">Graphic &amp; Editorial Designer</p>
    <h1>I design things you'll want to keep.<br><span class="script">And actually use.</span></h1>
    <p class="lede">I'm Daniella, an editorial designer. I make guided journals, stationery,
    books and other paper-based experiences.</p>
    <div class="cta-row">
      <a class="btn" href="/work/">See the work</a>
      <a class="link-arrow" href="/contact/">Get in touch →</a>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="grid-2">
      <div class="section-head" style="margin-bottom:0">
        <p class="eyebrow">What I Do</p>
        <h2>Physical products, thought through end to end</h2>
        <p>I'm interested in the whole process, not just the final layout: research →
        concept → visual direction → structure → design → refinement → final physical
        product. I like starting with the idea and the world around it before jumping into
        individual pages. Research, references, mood and visual language are a big part of
        how I naturally work.</p>
      </div>
      <div>
        <div style="margin-bottom:24px">
          <p class="eyebrow" style="margin-bottom:6px">Concept &amp; Visual Direction</p>
          <p style="margin:0">Moodboards, visual research, color, typography, imagery and
          graphic language, all built out before the detailed page design begins.</p>
        </div>
        <div style="margin-bottom:24px">
          <p class="eyebrow" style="margin-bottom:6px">Editorial &amp; Layout Design</p>
          <p style="margin:0">Typography, hierarchy, grids, pacing and rhythm, especially on
          longer projects where every page needs personality without losing the system.</p>
        </div>
        <div style="margin-bottom:24px">
          <p class="eyebrow" style="margin-bottom:6px">Author &amp; Self-Publishing</p>
          <p style="margin:0">I wrote, art directed and self-published my own children's book,
          in print, digital, Kindle and English. I know the whole road from manuscript to a
          book in readers' hands, and I can walk it with other authors.</p>
        </div>
        <div>
          <p class="eyebrow" style="margin-bottom:6px">Designing for Real Use</p>
          <p style="margin:0">Where someone will write, where their eye goes first, what
          happens when it's actually printed. A page can look beautiful and still be annoying
          to use, and I think about the second part too.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">Selected Work</p>
      <h2>A few things I've made</h2>
    </div>
    <div class="work-index">
      """ + work_rows + """
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="grid-2" style="align-items:center">
      <div>
        <p class="eyebrow">How I Work</p>
        <h2>First the excitement.<br><span class="script">Then the margins.</span></h2>
        <p>My process moves through a few natural stages. I like establishing the visual
        language early so the rest of the project has a clear direction, and for larger
        editorial projects, I think in systems rather than designing every page as a
        separate piece. Consistent enough to feel whole. Loose enough for individual pages
        to have personality.</p>
        """ + process_strip() + """
      </div>
      <div class="pull">&ldquo;<span class="mark">I</span> tend to notice when something is 2&nbsp;mm
      off. It's both a blessing and a minor character flaw.&rdquo;</div>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="grid-2" style="align-items:center">
      <figure class="img-frame">
        <img src="/images/about/portrait.webp" alt="Daniella Ley Suazo at her desk" loading="lazy">
      </figure>
      <div>
        <p class="eyebrow">Before This</p>
        <h2>Seven years, 50,000+ customers, one very useful lesson</h2>
        <p>Before working independently, I co-founded and ran a stationery and planning
        company in Peru, with physical retail stores and an online shop, planners and journals
        people came back to year after year. It gave me a practical understanding of the
        relationship between design, product and real people, which is still the thing I
        care about most.</p>
        <a class="link-arrow" href="/about/">More about me →</a>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container center">
    <p class="eyebrow">Say Hello</p>
    <h2>Have a paper product in mind?</h2>
    <p class="lede" style="margin-left:auto;margin-right:auto">Send a note about the project,
    what it is, and roughly where it stands.</p>
    <div class="cta-row" style="justify-content:center">
      <a class="btn" href="/contact/">Get in touch</a>
      <a class="link-arrow" href="/faq/">Or check the FAQ first →</a>
    </div>
  </div>
</section>
</main>
"""
    html += footer()
    write("index.html", html)


def render_work_index():
    path = "/work/"
    title = "Work, Daniella Ley Suazo"
    desc = ("A portfolio of journals, planners, guided workbooks and stationery collections "
            "designed by Daniella Ley Suazo, graphic and editorial designer.")
    jsonld = [breadcrumb_jsonld([("Home", "/"), ("Work", "/work/")])]
    work_rows = "".join(work_row(w, show_desc=True) for w in WORK)
    html = head(title, desc, path, jsonld=jsonld) + "<body>"
    html += '<a class="skip-link" href="#main">Skip to content</a>'
    html += nav("/work/")
    html += f"""<main id="main">
<section class="hero" style="border-bottom:none;padding-bottom:24px">
  <div class="container">
    <p class="eyebrow">Selected Work · 2022–2026</p>
    <h1>A few things I've made</h1>
    <p class="lede">Journals, planners, workbooks and a book of my own. Click into any
    project for the full story.</p>
  </div>
</section>
<section style="padding-top:8px">
  <div class="container">
    <div class="work-index">
      {work_rows}
    </div>
  </div>
</section>
</main>
"""
    html += footer()
    write("work/index.html", html)


def case_sections(item, slug, plain_title):
    out = ""
    for sec in item["sections"]:
        text = ""
        if sec.get("heading"):
            text = (f'<div class="case-text"><h2>{sec["heading"]}</h2>'
                    f'<p>{sec["text"]}</p></div>')
        rows = ""
        for row in sec.get("images", []):
            figs = "".join(
                f'<figure class="img-frame"><img src="/images/work/{slug}/{img}.webp" alt="{plain_title}, {cap}" loading="lazy"></figure>'
                for img, cap in row)
            rows += f'<div class="case-row{" two" if len(row) == 2 else ""}">{figs}</div>'
        out += f'<section class="case-section"><div class="container">{text}{rows}</div></section>\n'
    return out


def render_case_study(i):
    item = WORK[i]
    prev_item = WORK[i - 1] if i > 0 else WORK[-1]
    next_item = WORK[i + 1] if i < len(WORK) - 1 else WORK[0]
    slug = item["slug"]
    path = f"/work/{slug}/"
    plain_title = re.sub("&amp;", "&", item["title"])
    title = f"{plain_title}, Daniella Ley Suazo"
    desc = item["desc"][:158].rsplit(" ", 1)[0] + "…"
    og_image = f"{DOMAIN}/images/work/{slug}/{item['cover']}.webp"
    jsonld = [
        breadcrumb_jsonld([("Home", "/"), ("Work", "/work/"), (plain_title, path)]),
        {
            "@context": "https://schema.org", "@type": "CreativeWork",
            "name": plain_title, "creator": {"@type": "Person", "name": "Daniella Ley Suazo"},
            "about": item["desc"], "image": og_image, "url": DOMAIN + path,
        },
    ]
    tags_html = "".join(f"<span>{t}</span>" for t in item["tags"])
    roles_html = "".join(f"<li>{r}</li>" for r in item["roles"])

    cover_html = f"""<figure class="img-frame" style="margin-top:40px">
      <img src="/images/work/{slug}/{item['cover']}.webp" alt="{plain_title} cover" loading="eager" width="1800" height="1200">
    </figure>"""

    gallery_html = ""
    if item.get("sections"):
        gallery_html = case_sections(item, slug, plain_title)
    elif item.get("images"):
        cols = "".join(
            f'<figure class="img-frame gallery-img"><img src="/images/work/{slug}/{img}.webp" alt="{plain_title}, {cap}" loading="lazy"></figure>'
            for img, cap in item["images"]
        )
        cols_class = "grid-2" if len(item["images"]) <= 2 else "grid-3"
        gallery_html = f'<section><div class="container"><div class="{cols_class}">{cols}</div></div></section>'

    before_after_html = ""
    if item.get("before_after"):
        b, a = item["before_after"]
        before_after_html = f"""<section class="alt">
  <div class="container">
    <div class="section-head"><p class="eyebrow">Before / After</p>
    <h2>Finding the visual thread</h2></div>
    <div class="before-after">
      <div><p class="label">Before</p><figure><img src="/images/work/{slug}/{b}.webp" alt="{plain_title} before refinement" loading="lazy"></figure></div>
      <div><p class="label">After</p><figure><img src="/images/work/{slug}/{a}.webp" alt="{plain_title} after refinement" loading="lazy"></figure></div>
    </div>
  </div>
</section>"""

    extra_html = ""
    if item.get("extra"):
        extra_html = f'<section><div class="container"><p class="pull" style="max-width:42ch">{item["extra"]}</p></div></section>'

    links_html = ""
    if item.get("links"):
        btns = "".join(f'<a class="btn" href="{u}" style="margin:0 12px 12px 0">{l}</a>' for l, u in item["links"])
        links_html = f'<section><div class="container"><div class="cta-row">{btns}</div></div></section>'

    html = head(title, desc, path, og_image=og_image, jsonld=jsonld) + "<body>"
    html += '<a class="skip-link" href="#main">Skip to content</a>'
    html += nav("/work/")
    html += f"""<main id="main">
<section class="hero case-hero">
  <div class="container">
    <p class="eyebrow">{item['eyebrow']}</p>
    <h1>{item['title']}</h1>
    <div class="case-mood-row">{tags_html}</div>
    <div class="grid-2" style="margin-top:34px;align-items:start">
      <p class="lede" style="max-width:56ch">{item['desc']}</p>
      <ul class="case-role-list">{roles_html}</ul>
    </div>
    {cover_html}
  </div>
</section>
{gallery_html}
{before_after_html}
{extra_html}
{links_html}
<nav class="case-nav">
  <div class="container" style="display:flex;justify-content:space-between;width:100%">
    <a href="/work/{prev_item['slug']}/">← {re.sub("&amp;","&",prev_item['title'])}</a>
    <a href="/work/">All work</a>
    <a href="/work/{next_item['slug']}/">{re.sub("&amp;","&",next_item['title'])} →</a>
  </div>
</nav>
</main>
"""
    html += footer()
    write(f"work/{slug}/index.html", html)


def render_about():
    path = "/about/"
    title = "About, Daniella Ley Suazo"
    desc = ("Graphic and editorial designer Daniella Ley Suazo on her background, process, and "
            "the seven years she spent building a stationery brand from the ground up.")
    jsonld = [person_jsonld(), breadcrumb_jsonld([("Home", "/"), ("About", "/about/")])]
    html = head(title, desc, path, jsonld=jsonld) + "<body>"
    html += '<a class="skip-link" href="#main">Skip to content</a>'
    html += nav("/about/")
    html += """<main id="main">
<section class="hero">
  <div class="container grid-2" style="align-items:center;border:none">
    <div>
      <p class="eyebrow">About</p>
      <h1>Daniella Ley Suazo</h1>
      <p class="lede">Graphic and editorial designer. Currently based wherever the family's
      compass points next. Remote work has never been the exception for me, it's the
      default.</p>
    </div>
    <figure class="img-frame">
      <img src="/images/about/portrait.webp" alt="Daniella Ley Suazo" loading="eager">
    </figure>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="grid-2" style="align-items:center">
      <p class="pull" style="max-width:none">What is this trying to make someone feel,
      understand, or do?</p>
      <div>
        <p class="eyebrow">How I Think About Design</p>
        <p>I'm very curious by nature. I like researching before designing, asking
        questions, looking at references, understanding the context, figuring out what makes
        an idea interesting before deciding how it should look. I don't always want to start
        with &ldquo;What should this page look like?&rdquo; I usually want to start with what's
        on the left. From there, the visual decisions become much more interesting.</p>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">My Background</p>
      <h2>Seven years, 50,000+ customers</h2>
    </div>
    <div class="grid-2">
      <p>Before working independently as a designer, I co-founded and ran a stationery and
      planning company in Peru for around seven years. We created planners, journals,
      stationery and other paper products, and built a community of more than 50,000
      customers around the brand, with several physical retail locations as well as our
      online business.</p>
      <p>That experience shaped the way I think about design. I wasn't only designing
      something that needed to look good. I was designing something that had to be
      manufactured, printed, packaged, sold, used, and hopefully loved enough for someone to
      keep coming back to it. It gave me a very practical understanding of the relationship
      between design, product and real people.</p>
    </div>
    <div class="grid-3" style="margin-top:40px">
      <figure class="img-frame gallery-img"><img src="/images/about/happy-place-1.webp" alt="A quiet corner of the studio" loading="lazy"></figure>
      <figure class="img-frame gallery-img"><img src="/images/about/moka-1.webp" alt="Coffee before the workday starts" loading="lazy"></figure>
      <figure class="img-frame gallery-img"><img src="/images/about/happy-place-2.webp" alt="Where the work happens" loading="lazy"></figure>
    </div>
  </div>
</section>

<section class="alt">
  <div class="container">
    <div class="section-head">
      <p class="eyebrow">How I Work</p>
      <h2>Research → Concept → Visual Direction → Design System → Layout → Refinement</h2>
    </div>
    <div class="grid-2">
      <p>I like establishing the visual language early so the rest of the project has a
      clear direction. For larger editorial projects, I think in systems rather than
      designing every page as a completely separate piece, which helps create consistency
      while still allowing individual pages to have personality.</p>
      <div>
        <p class="eyebrow" style="margin-bottom:8px">On Details</p>
        <p>I'm quite obsessive about them. Probably more than is strictly necessary. A tiny
        alignment issue, inconsistent spacing, or something that feels slightly &ldquo;off&rdquo;
        can bother me until I fix it. In editorial design, that obsession is useful, because small
        inconsistencies multiply quickly across a 100-page product.</p>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="grid-2">
      <div>
        <p class="eyebrow">Tools</p>
        <p style="margin-top:10px">Adobe InDesign, Illustrator and Photoshop. I'm
        particularly comfortable with InDesign for editorial, journal, planner and print
        projects. Canva, when a project calls for it. And AI tools as part of my creative and
        organizational workflow, mainly to research, explore ideas, structure information and
        make the repetitive parts more efficient.</p>
      </div>
      <div>
        <p class="eyebrow">Projects I Particularly Enjoy</p>
        <ul class="case-role-list" style="margin-top:10px">
          <li>Journals &amp; guided journals</li>
          <li>Planners &amp; organizational products</li>
          <li>Stationery &amp; paper goods</li>
          <li>Travel journals, guides &amp; travel products</li>
          <li>Wellness &amp; self-reflection products</li>
          <li>Educational &amp; activity products</li>
          <li>Editorial publications</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="alt center">
  <div class="container">
    <p class="pull" style="margin:0 auto 24px;max-width:30ch">I design things you'll
    want to keep. And actually use.</p>
    <a class="btn" href="/contact/">Get in touch</a>
  </div>
</section>
</main>
"""
    html += footer()
    write("about/index.html", html)


def render_faq():
    path = "/faq/"
    title = "FAQ, Daniella Ley Suazo"
    desc = ("Answers to common questions about working with editorial designer Daniella Ley "
            "Suazo: process, tools, scope and how to get started.")
    faqpage = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQS
        ]
    }
    jsonld = [faqpage, breadcrumb_jsonld([("Home", "/"), ("FAQ", "/faq/")])]
    items_html = ""
    for q, a in FAQS:
        items_html += f"""<details class="faq-item">
  <summary>{q}<span class="plus">+</span></summary>
  <p class="a">{a}</p>
</details>
"""
    html = head(title, desc, path, jsonld=jsonld) + "<body>"
    html += '<a class="skip-link" href="#main">Skip to content</a>'
    html += nav("/faq/")
    html += f"""<main id="main">
<section class="hero" style="padding-bottom:0;border-bottom:none">
  <div class="container">
    <p class="eyebrow">FAQ</p>
    <h1>Questions, answered</h1>
    <p class="lede">The things people usually ask before we start working together.</p>
  </div>
</section>
<section>
  <div class="container" style="max-width:820px">
    {items_html}
  </div>
</section>
<section class="alt center">
  <div class="container">
    <p class="eyebrow">Still curious?</p>
    <h2>Ask me directly</h2>
    <a class="btn" href="/contact/">Get in touch</a>
  </div>
</section>
</main>
"""
    html += footer()
    write("faq/index.html", html)


def render_contact():
    path = "/contact/"
    title = "Contact, Daniella Ley Suazo"
    desc = "Get in touch with graphic and editorial designer Daniella Ley Suazo by form, email or WhatsApp."
    jsonld = [breadcrumb_jsonld([("Home", "/"), ("Contact", "/contact/")]), {
        "@context": "https://schema.org", "@type": "ContactPage", "url": DOMAIN + path,
    }]
    html = head(title, desc, path, jsonld=jsonld) + "<body>"
    html += '<a class="skip-link" href="#main">Skip to content</a>'
    html += nav("/contact/")
    html += f"""<main id="main">
<section class="hero" style="padding-bottom:0;border-bottom:none">
  <div class="container">
    <p class="eyebrow">Get in Touch</p>
    <h1>Let's talk about your project</h1>
    <p class="lede">Tell me a bit about what you're working on. A form, an email, or a
    WhatsApp message all reach me. I try to reply within a couple of days.</p>
  </div>
</section>
<section style="padding-top:8px">
  <div class="container">
    <div class="contact-grid">
      <form class="contact-card" id="contactForm" novalidate>
        <div class="field">
          <label for="name">Name</label>
          <input type="text" id="name" name="name" required autocomplete="name">
        </div>
        <div class="field">
          <label for="email">Email</label>
          <input type="email" id="email" name="email" required autocomplete="email">
        </div>
        <div class="field">
          <label for="message">Tell me about the project</label>
          <textarea id="message" name="message" required placeholder="What it is, roughly where it stands, and what kind of help you're after."></textarea>
        </div>
        <!-- honeypot, hidden from real people -->
        <div style="position:absolute;left:-9999px" aria-hidden="true">
          <label for="company">Company</label>
          <input type="text" id="company" name="company" tabindex="-1" autocomplete="off">
        </div>
        <button class="btn" type="submit" style="width:100%;justify-content:center">Send message</button>
        <p class="form-note">This goes straight to {EMAIL}. No newsletter, no spam.</p>
        <p class="form-status" id="formStatus" role="status"></p>
      </form>
      <div>
        <div class="contact-direct">
          <a href="mailto:{EMAIL}"><span class="k">Email</span><span class="v">{EMAIL}</span></a>
          <a href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener"><span class="k">WhatsApp</span><span class="v">+31 6 17 26 21 28</span></a>
        </div>
        <hr class="hair" style="margin:26px 0">
        <p class="small-print">Based across time zones, and used to it, and happy to work with
        people anywhere. If you'd rather skip the form, email or WhatsApp work just as well.</p>
      </div>
    </div>
  </div>
</section>
</main>
"""
    html += footer()
    write("contact/index.html", html)


def render_404():
    path = "/404.html"
    title = "Page not found, Daniella Ley Suazo"
    desc = "The page you're looking for doesn't exist."
    html = head(title, desc, "/404", noindex=True) + "<body>"
    html += nav("")
    html += """<main id="main">
<section class="hero center">
  <div class="container">
    <p class="eyebrow">404</p>
    <h1>That page wandered off.</h1>
    <p class="lede" style="margin-left:auto;margin-right:auto">Even the best-organized
    journal loses a page sometimes.</p>
    <div class="cta-row" style="justify-content:center"><a class="btn" href="/">Back to home</a></div>
  </div>
</section>
</main>
"""
    html += footer()
    write("404.html", html)


def render_sitemap():
    urls = ["/", "/work/", "/about/", "/faq/", "/contact/"] + [f"/work/{w['slug']}/" for w in WORK]
    items = "".join(
        f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls
    )
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{items}</urlset>
"""
    write("sitemap.xml", xml)


def render_robots():
    txt = f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n"
    write("robots.txt", txt)


def render_js():
    js = """// Contact form -> Worker endpoint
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
      status.textContent = "Thanks, that's on its way. I'll get back to you soon.";
      form.reset();
    } catch (err) {
      status.className = 'form-status err';
      status.textContent = "That didn't send. Please try again, or email hola@daniellaley.com directly.";
    } finally {
      btn.disabled = false; btn.textContent = 'Send message';
    }
  });
})();
"""
    write("js/main.js", js)


def main():
    render_home()
    render_work_index()
    for i in range(len(WORK)):
        render_case_study(i)
    render_about()
    render_faq()
    render_contact()
    render_404()
    render_sitemap()
    render_robots()
    render_js()


if __name__ == "__main__":
    main()


