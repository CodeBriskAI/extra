"""Builds the five concept pages in Rizwan's my-web-design-style.

Run: python3 gen3.py <output dir>
Every page is one HTML file: CSS inline, fonts and Lenis from CDNs, media hotlinked from Pexels.
"""
import html, os, sys, urllib.parse

OUT = sys.argv[1]
def e(s): return html.escape(s, quote=True)
PX = "https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?auto=compress&cs=tinysrgb&w={1}"
def px(i, w=1600): return PX.format(i, w)

ICON = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "pin": '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "star": '<path fill="currentColor" stroke="none" d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 "camera": '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
}
def ic(n, s=20): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

CSS = r"""
:root{%TOKENS%;--maxw:1180px;--r:22px}
*{box-sizing:border-box;min-width:0}
html{font-size:100%;scroll-padding-top:110px;overflow-x:clip}
body{margin:0;background:var(--light);color:var(--dark);font:500 1.125rem/1.6 'Montserrat',system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
img,video{display:block;max-width:100%}
a{color:inherit}
h1,h2,h3{font-weight:700;letter-spacing:-.02em;margin:0}
.wrap{max-width:var(--maxw);margin-inline:auto;padding-inline:max(5vw,20px)}
.eyebrow{font-size:.8125rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--accent-ink);margin:0 0 1.1rem}
.on-dark .eyebrow{color:var(--accent-dark)}
.soft{font-weight:400;color:var(--accent-ink)}
.on-dark .soft{color:var(--accent-dark)}
.muted{color:var(--dark);opacity:.86}
.on-dark{background:var(--dark);color:var(--light)}
.on-dark .muted{color:var(--light);opacity:.88}

/* concept strip */
.strip{background:#0b0b0b;color:#f2f2f2;font-size:.8125rem;line-height:1.45;text-align:center;padding:.55rem 1rem;position:relative;z-index:60}
.strip a{color:#fff;font-weight:700}

/* nav */
.nav{position:fixed;left:50%;top:52px;transform:translateX(-50%);z-index:50;width:min(var(--maxw),calc(100% - 32px));display:flex;align-items:center;justify-content:space-between;gap:1rem;background:var(--dark);color:var(--light);border-radius:999px;padding:.55rem .6rem .55rem 1.4rem;box-shadow:0 30px 60px -20px var(--shadow)}
.nav.up{top:14px}
.nav{transition:top .35s ease}
.brand{font-weight:800;font-size:1.05rem;text-decoration:none;white-space:nowrap}
.brand span{color:var(--accent-dark)}
.links{display:flex;gap:.25rem;font-size:.9375rem;font-weight:600}
.links a{text-decoration:none;padding:.55rem .95rem;border-radius:999px}
.links a:hover{background:var(--light);color:var(--dark)}
.pill{display:inline-flex;align-items:center;gap:.55rem;min-height:48px;padding:.8rem 1.4rem;border-radius:999px;background:var(--btn);color:var(--btn-ink);font-weight:700;font-size:1rem;text-decoration:none;border:0;cursor:pointer;will-change:transform}
.pill.sm{min-height:44px;padding:.6rem 1.1rem;font-size:.9375rem}
.textlink{font-weight:600;text-decoration:none;border-bottom:2px solid currentColor;padding-bottom:2px}
.burger{display:none;width:48px;height:48px;border-radius:999px;border:0;background:var(--light);color:var(--dark);cursor:pointer}
.burger span{display:block;width:20px;height:2px;background:currentColor;margin:5px auto}
.overlay{position:fixed;inset:0;z-index:70;background:var(--dark);color:var(--light);display:flex;flex-direction:column;justify-content:center;padding:0 8vw;transform:translateY(-100%);transition:transform .55s cubic-bezier(.7,0,.2,1)}
.overlay.open{transform:none}
.overlay a{font-size:clamp(2rem,9vw,3.2rem);font-weight:700;text-decoration:none;padding:.3rem 0;display:block}
.overlay .close{position:absolute;top:22px;right:22px;width:52px;height:52px;border-radius:999px;border:2px solid var(--light);background:none;color:var(--light);font-size:1.6rem;cursor:pointer}

/* hero */
.hero{position:relative;min-height:calc(100svh - 34px);display:flex;align-items:center;overflow:hidden;background:var(--dark);color:#fff}
.media{position:absolute;inset:-6%;will-change:transform}
.media video,.media img{width:100%;height:100%;object-fit:cover;filter:saturate(.8) contrast(1.05)}
.grade{position:absolute;inset:0;background:var(--grade);mix-blend-mode:multiply}
.read{position:absolute;inset:0;background:linear-gradient(90deg,var(--dark) 0%,rgba(0,0,0,0) 72%)}
.hero .wrap{position:relative;z-index:2;width:100%;padding-top:7rem;padding-bottom:6rem}
.hero h1{font-size:clamp(2.6rem,6.4vw,5.4rem);line-height:1.04;max-width:12.5em}
.hero h1 .soft{color:var(--accent-dark)}
.intro{font-size:clamp(1.1875rem,1.6vw,1.375rem);font-weight:500;line-height:1.55;color:rgba(255,255,255,.92);text-shadow:0 2px 18px rgba(0,0,0,.45);max-width:32em;margin:1.6rem 0 0}
.ctas{display:flex;flex-wrap:wrap;align-items:center;gap:1.4rem;margin-top:2.2rem}
.proofline{display:inline-flex;align-items:center;gap:.6rem;margin-top:2.2rem;font-size:1rem;font-weight:600;color:rgba(255,255,255,.92)}
.proofline .stars{color:var(--accent-dark);display:inline-flex;gap:2px}
.hero-foot{position:absolute;left:0;right:0;bottom:0;z-index:2}
@media (max-width:600px){.hero-foot .wrap span:first-child{display:none}.hero-foot .wrap{justify-content:flex-end}}
.hero-foot .wrap{display:flex;justify-content:space-between;border-top:1px solid rgba(255,255,255,.28);padding-block:1rem;font-size:.8125rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.9)}

/* masked lines */
.line{display:block;overflow:hidden;padding-bottom:.06em}
.line>span{display:block;transform:translateY(105%);transition:transform 1s cubic-bezier(.2,.8,.2,1)}
.in .line>span{transform:none}
.line:nth-child(2)>span{transition-delay:.12s}
.line:nth-child(3)>span{transition-delay:.24s}

/* sections */
section{position:relative}
.pad{padding-block:clamp(5rem,10vw,8.5rem)}
.head2{font-size:clamp(2.2rem,4.4vw,3.6rem);line-height:1.08}
.split{display:grid;grid-template-columns:1.1fr 1fr;gap:3rem;align-items:end}
.figs{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;border-top:1px solid var(--line);margin-top:3.2rem;padding-top:2.4rem}
.fig b{display:block;font-size:clamp(3rem,6.5vw,5.2rem);line-height:1;font-weight:800;letter-spacing:-.03em}
.fig span{display:block;margin-top:.6rem;font-size:1rem;font-weight:600}
.src{margin-top:1.6rem;font-size:.875rem;font-weight:600;opacity:.86}

/* services index */
.svc{display:grid;grid-template-columns:1fr 1.25fr;gap:4rem}
.svc-left{position:sticky;top:140px;align-self:start}
.counter{display:flex;align-items:baseline;gap:.4rem;margin-top:2.4rem;font-weight:800;color:var(--accent-ink)}
.counter .roll{display:block;height:1.1em;overflow:hidden;font-size:3.4rem;line-height:1.1}
.counter .roll span{display:block;transition:transform .55s cubic-bezier(.7,0,.2,1)}
.counter small{font-size:1rem;font-weight:700;color:var(--dark)}
.rows{border-top:1px solid var(--line)}
.row{display:grid;grid-template-columns:3.2rem 1fr;gap:1.2rem;padding:2rem 0;border-bottom:1px solid var(--line)}
.row .n{font-weight:800;font-size:.9375rem;color:var(--accent-ink);padding-top:.55rem}
.row h3{font-size:clamp(1.6rem,2.6vw,2.1rem)}
.row p{margin:.4rem 0 0}

/* feature */
.feat{display:grid;grid-template-columns:1fr 1.1fr;gap:4rem;align-items:center}
.ticks{list-style:none;padding:0;margin:2rem 0 0;display:grid;gap:1rem}
.ticks li{display:flex;gap:.8rem;align-items:flex-start}
.ticks svg{flex:none;margin-top:.25rem;color:var(--accent-dark)}
.photo{position:relative}
.photo img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:var(--r);border:2px solid var(--accent);box-shadow:0 30px 60px -20px var(--shadow)}
.ui{position:absolute;left:-2.2rem;bottom:2.2rem;width:min(320px,80%);background:var(--light);color:var(--dark);border:2px solid var(--accent);border-radius:18px;padding:1.2rem 1.3rem;box-shadow:0 30px 60px -20px var(--shadow)}
.ui small{display:block;font-size:.8125rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--accent-ink)}
.ui b{display:block;font-size:1.25rem;margin-top:.3rem}
.ui .bar{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:.9rem}
.ui .bar i{height:6px;border-radius:6px;background:var(--line)}
.ui .bar i.on{background:var(--accent-ink)}
.ui p{margin:.7rem 0 0;font-size:.9375rem}

/* marquee */
.marquee{border-block:1px solid rgba(255,255,255,.2);overflow:hidden;padding-block:1.4rem}
.track{display:flex;gap:2.4rem;width:max-content;animation:mq 38s linear infinite}
.track span{font-size:clamp(2rem,4vw,3.2rem);font-weight:800;color:transparent;-webkit-text-stroke:1.5px rgba(255,255,255,.75);white-space:nowrap}
.track i{width:10px;height:10px;border-radius:99px;background:var(--accent);align-self:center}
@keyframes mq{to{transform:translateX(-50%)}}

/* booking */
.book{display:grid;grid-template-columns:1fr 1.25fr;gap:4rem;align-items:start}
.card{background:#fff;border:2px solid var(--accent);border-radius:var(--r);padding:clamp(1.4rem,3vw,2.4rem);box-shadow:0 30px 60px -20px var(--shadow);overflow:hidden;position:relative}
.lbl{display:block;font-weight:700;font-size:1rem;margin:0 0 .6rem}
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin-bottom:1.6rem}
.chip input{position:absolute;opacity:0;pointer-events:none}
.chip span{display:inline-flex;align-items:center;min-height:44px;padding:.55rem 1rem;border-radius:999px;border:2px solid var(--line);font-weight:600;font-size:.9375rem;cursor:pointer}
.chip input:checked+span{background:var(--dark);border-color:var(--dark);color:var(--light)}
.chip input:focus-visible+span{outline:3px solid var(--accent-ink);outline-offset:2px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:1rem}
.field{width:100%;min-height:52px;border:2px solid var(--line);border-radius:14px;padding:.75rem 1rem;font:500 1rem 'Montserrat',sans-serif;color:var(--dark);background:#fff;margin-bottom:1rem}
.field:focus{outline:3px solid var(--accent-ink);outline-offset:1px}
.drop{display:flex;align-items:center;gap:1rem;border:2px dashed var(--accent-ink);border-radius:14px;padding:1rem 1.2rem;margin-bottom:1rem;cursor:pointer;font-weight:600}
.panes{display:grid}
.panes>*{grid-area:1/1;transition:transform .7s cubic-bezier(.7,0,.2,1)}
.done{transform:translateX(110%);display:flex;flex-direction:column;justify-content:center}
.sent .form-pane{transform:translateX(-110%)}
.sent .done{transform:none}
.done h3{font-size:2rem;margin-top:1rem}

/* visit */
.visit{display:grid;grid-template-columns:1fr 1.2fr;gap:3rem;align-items:stretch}
.vrow{display:flex;gap:1rem;padding:1.3rem 0;border-bottom:1px solid var(--line)}
.vrow svg{flex:none;margin-top:.2rem;color:var(--accent-ink)}
.vrow b{display:block}
.map{width:100%;min-height:380px;height:100%;border:2px solid var(--accent);border-radius:var(--r);box-shadow:0 30px 60px -20px var(--shadow)}

/* closing */
.close-cta{text-align:center}
.close-cta h2{font-size:clamp(2.6rem,6vw,4.6rem);line-height:1.05}
.contacts{display:flex;flex-wrap:wrap;justify-content:center;gap:1rem 2.4rem;margin-top:2.4rem;font-size:1.25rem;font-weight:600}
.contacts a{color:#fff;text-decoration:none;border-bottom:2px solid var(--accent-dark);padding-bottom:2px}.contacts a:hover{color:var(--accent-dark)}
.foot{border-top:1px solid rgba(255,255,255,.2);margin-top:5rem;padding-top:1.4rem;display:flex;flex-wrap:wrap;justify-content:space-between;gap:1rem;font-size:.875rem;color:rgba(255,255,255,.86)}

/* scroll-tied entrances: set by script */
[data-from]{will-change:transform}

.grain{position:fixed;inset:0;pointer-events:none;z-index:80;opacity:.05;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}

a:focus-visible,button:focus-visible{outline:3px solid var(--accent-dark);outline-offset:3px}

@media (max-width:900px){
  .links,.nav .pill{display:none}
  .burger{display:block}
  .nav{top:46px;padding-left:1.2rem}
  .split,.svc,.feat,.book,.visit{grid-template-columns:1fr;gap:2.4rem}
  .svc-left{position:static}
  .counter{display:none}
  .figs{grid-template-columns:1fr 1fr}
  .ui{left:1rem;bottom:1rem}
  .read{background:linear-gradient(180deg,rgba(0,0,0,.15) 0%,var(--dark) 92%)}
  .hero{align-items:flex-end}
}
@media (max-width:560px){.grid2{grid-template-columns:1fr}.figs{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){
  .line>span{transform:none;transition:none}
  .track{animation:none}
  .media{transform:none!important}
  [data-from]{transform:none!important}
  .overlay,.panes>*,.counter .roll span{transition:none}
  .grain{display:none}
}
"""

JS = r"""
{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mobile = () => innerWidth <= 900;
  let lenis = null;
  if (window.Lenis && !reduce) {
    lenis = new Lenis({lerp: .1});
    const raf = t => { lenis.raf(t); requestAnimationFrame(raf); };
    requestAnimationFrame(raf);
  }
  const go = h => { const t = document.querySelector(h); if (!t) return; lenis ? lenis.scrollTo(t, {offset: -100}) : t.scrollIntoView(); };
  document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', ev => {
    const h = a.getAttribute('href'); if (h.length < 2) return; ev.preventDefault(); closeMenu(); go(h);
  }));

  // hero entrance on load, headings rise when they come into view
  requestAnimationFrame(() => document.querySelector('.hero').classList.add('in'));
  const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), {rootMargin: '0px 0px -8% 0px'});
  document.querySelectorAll('.rise').forEach(el => io.observe(el));

  // menu
  const ov = document.getElementById('menu');
  function closeMenu(){ ov.classList.remove('open'); ov.setAttribute('aria-hidden','true'); }
  document.getElementById('burger').onclick = () => { ov.classList.add('open'); ov.setAttribute('aria-hidden','false'); };
  document.getElementById('menu-close').onclick = closeMenu;

  // scroll-tied entrances, hero parallax, nav position, rolling index
  const movers = [...document.querySelectorAll('[data-from]')];
  const media = document.querySelector('.media');
  const nav = document.querySelector('.nav');
  const rows = [...document.querySelectorAll('.row')];
  const roll = document.querySelector('.counter .roll span');
  let px = 0, py = 0, cur = -1;
  addEventListener('pointermove', ev => { px = ev.clientX / innerWidth - .5; py = ev.clientY / innerHeight - .5; });
  const ease = p => 1 - Math.pow(1 - p, 3);
  function frame(){
    const vh = innerHeight, y = scrollY;
    nav.classList.toggle('up', y > 40);
    if (!reduce) {
      if (media) media.style.transform = `translate3d(${px * -18}px, ${y * .18 + py * -12}px, 0) scale(1.06)`;
      for (const el of movers) {
        if (mobile()) { el.style.transform = 'none'; continue; }
        const sec = el.closest('section').getBoundingClientRect();
        const p = ease(Math.min(1, Math.max(0, (vh - sec.top) / (vh * .75))));
        const dir = el.dataset.from === 'left' ? -1 : 1;
        el.style.transform = `translate3d(${dir * (1 - p) * 55}vw,0,0)`;
      }
    }
    if (roll && rows.length) {
      let idx = 0;
      rows.forEach((r, i) => { if (r.getBoundingClientRect().top < vh * .55) idx = i; });
      if (idx !== cur) { cur = idx; roll.style.transform = `translateY(${-idx * 1.1}em)`; }
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);

  // magnetic buttons
  if (!reduce) document.querySelectorAll('.mag').forEach(b => {
    b.addEventListener('pointermove', ev => { const r = b.getBoundingClientRect(); b.style.transform = `translate(${(ev.clientX - r.left - r.width / 2) * .22}px, ${(ev.clientY - r.top - r.height / 2) * .3}px)`; });
    b.addEventListener('pointerleave', () => { b.style.transform = ''; });
  });

  // day chips, with today's local date
  const days = document.getElementById('days');
  const d = new Date(); let out = '';
  for (let i = 1; i <= 6; i++) {
    const x = new Date(d.getFullYear(), d.getMonth(), d.getDate() + i);
    const lab = x.toLocaleDateString('en-US', {weekday: 'short'}) + ' ' + x.getDate();
    out += '<label class="chip"><input type="radio" name="day" id="day-' + i + '"' + (i === 1 ? ' checked' : '') + '><span>' + lab + '</span></label>';
  }
  days.innerHTML = out;
  document.getElementById('bf').addEventListener('submit', ev => { ev.preventDefault(); ev.target.closest('.panes').classList.add('sent'); });
}
"""

def page(b):
    p = b["pal"]
    tokens = ";".join(f"--{k}:{v}" for k, v in p.items())
    tel = "+1" + b["phone"].replace("-", "")
    if b["hero"].get("video"):
        media = f'<video autoplay muted loop playsinline poster="{b["hero"]["poster"]}" aria-hidden="true"><source src="{b["hero"]["video"]}" type="video/mp4"></video>'
    else:
        media = f'<img src="{b["hero"]["img"]}" alt="">'
    full = int(float(b["rating"]) + .25)
    stars = ic("star", 18) * full
    svc_rows = "".join(f'<div class="row" data-from="right"><span class="n">{i+1:02d}</span><div><h3>{e(t)}</h3><p class="muted">{e(x)}</p></div></div>' for i, (t, x) in enumerate(b["services"]))
    roll = "".join(f"<span>{i+1:02d}</span>" for i in range(len(b["services"])))
    roll = f'<span class="roll"><span>{"<br>".join(f"{i+1:02d}" for i in range(len(b["services"])))}</span></span>'
    ticks = "".join(f"<li>{ic('check',22)}<span>{e(t)}</span></li>" for t in b["feat"]["ticks"])
    bars = "".join(f'<i class="{"on" if i < b["feat"]["ui_step"] else ""}"></i>' for i in range(4))
    words = "".join(f"<span>{e(w)}</span><i></i>" for w in b["marquee"])
    chips = "".join(f'<label class="chip"><input type="radio" name="svc" id="svc-{i}"{" checked" if i == 0 else ""}><span>{e(c)}</span></label>' for i, c in enumerate(b["chips"]))
    mapq = urllib.parse.quote(b["name"] + ", " + b["address"])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(b["name"])} concept</title>
<meta name="description" content="A website design concept by Codebrisk for {e(b["name"])}. Not the official website of the business.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/lenis@1.1.13/dist/lenis.css">
<style>{CSS.replace("%TOKENS%", tokens)}</style>
</head>
<body>
<div class="strip">Design concept by <a href="https://codebrisk.com">Codebrisk</a> for {e(b["name"])}. Not the business's official website; text is sample content.</div>

<nav class="nav" aria-label="Main">
  <a class="brand" href="#top">{e(b["short"])}<span>.</span></a>
  <div class="links"><a href="#services">Services</a><a href="#feature">{e(b["feat"]["nav"])}</a><a href="#visit">Visit</a></div>
  <a class="pill sm mag" href="#book">{e(b["cta_short"])}</a>
  <button class="burger" id="burger" aria-label="Open menu"><span></span><span></span><span></span></button>
</nav>
<div class="overlay" id="menu" aria-hidden="true">
  <button class="close" id="menu-close" aria-label="Close menu">&times;</button>
  <a href="#services">Services</a><a href="#feature">{e(b["feat"]["nav"])}</a><a href="#book">{e(b["cta_short"])}</a><a href="#visit">Visit</a><a href="tel:{tel}">{e(b["phone_disp"])}</a>
</div>

<header class="hero" id="top">
  <div class="media">{media}<div class="grade"></div></div>
  <div class="read"></div>
  <div class="wrap">
    <p class="eyebrow" style="color:var(--accent-dark)">{e(b["eyebrow"])}</p>
    <h1><span class="line"><span>{e(b["h1"][0])}</span></span><span class="line"><span>{e(b["h1"][1])}</span></span><span class="line"><span class="soft">{e(b["h1"][2])}</span></span></h1>
    <p class="intro">{e(b["intro"])}</p>
    <div class="ctas"><a class="pill mag" href="#book">{e(b["cta"])} {ic("arrow",18)}</a><a class="textlink" href="tel:{tel}">Call {e(b["phone_disp"])}</a></div>
    <div class="proofline"><span class="stars">{stars}</span>{b["rating"]} from {b["reviews"]} Google reviews</div>
  </div>
  <div class="hero-foot"><div class="wrap"><span>{e(b["tag"])}</span><span>Scroll</span></div></div>
</header>

<main>
<section class="pad">
  <div class="wrap">
    <div class="split">
      <h2 class="head2 rise"><span class="line"><span>{e(b["proof"][0])}</span></span><span class="line"><span class="soft">{e(b["proof"][1])}</span></span></h2>
      <p class="muted" style="margin:0;max-width:26em">{e(b["proof_text"])}</p>
    </div>
    <div class="figs">
      <div class="fig" data-from="left"><b>{b["rating"]}</b><span>Average Google rating</span></div>
      <div class="fig" data-from="left"><b>{b["reviews"]}</b><span>Google reviews</span></div>
      <div class="fig" data-from="left"><b>24/7</b><span>{e(b["fig3"])}</span></div>
    </div>
    <p class="src">Rating and review count from Google Maps, December 2026.</p>
  </div>
</section>

<section class="pad" id="services" style="padding-top:0">
  <div class="wrap svc">
    <div class="svc-left">
      <p class="eyebrow">Services</p>
      <h2 class="head2 rise"><span class="line"><span>{e(b["svc_title"][0])}</span></span><span class="line"><span class="soft">{e(b["svc_title"][1])}</span></span></h2>
      <p class="muted" style="max-width:24em">{e(b["svc_text"])}</p>
      <div class="counter">{roll}<small>/ {len(b["services"]):02d}</small></div>
    </div>
    <div class="rows">{svc_rows}</div>
  </div>
</section>

<section class="on-dark pad" id="feature">
  <div class="wrap feat">
    <div data-from="left">
      <p class="eyebrow">{e(b["feat"]["eyebrow"])}</p>
      <h2 class="head2"><span>{e(b["feat"]["title"][0])}</span><br><span class="soft">{e(b["feat"]["title"][1])}</span></h2>
      <p class="muted" style="margin-top:1.4rem;max-width:30em">{e(b["feat"]["text"])}</p>
      <ul class="ticks">{ticks}</ul>
    </div>
    <div class="photo" data-from="right">
      <img src="{b["feat"]["img"]}" alt="{e(b["feat"]["alt"])}" loading="lazy">
      <div class="ui"><small>{e(b["feat"]["ui_label"])}</small><b>{e(b["feat"]["ui_title"])}</b><div class="bar">{bars}</div><p>{e(b["feat"]["ui_text"])}</p></div>
    </div>
  </div>
  <div class="marquee" style="margin-top:clamp(4rem,8vw,7rem)" aria-hidden="true"><div class="track">{words}{words}</div></div>
</section>

<section class="pad" id="book">
  <div class="wrap book">
    <div>
      <p class="eyebrow">{e(b["cta_short"])}</p>
      <h2 class="head2 rise"><span class="line"><span>{e(b["form_title"][0])}</span></span><span class="line"><span class="soft">{e(b["form_title"][1])}</span></span></h2>
      <p class="muted" style="max-width:24em">{e(b["form_text"])}</p>
      <p style="margin-top:1.6rem"><a class="textlink" href="tel:{tel}">Or call {e(b["phone_disp"])}</a></p>
    </div>
    <div class="card"><div class="panes">
      <form id="bf" class="form-pane">
        <span class="lbl">{e(b["chip_label"])}</span>
        <div class="chips">{chips}</div>
        <span class="lbl">Which day suits you?</span>
        <div class="chips" id="days"></div>
        <div class="grid2">
          <label><span class="lbl">Your name</span><input class="field" id="bf-name" autocomplete="name" required></label>
          <label><span class="lbl">Phone</span><input class="field" id="bf-phone" type="tel" autocomplete="tel" required></label>
        </div>
        {b.get("extra","")}
        <label><span class="lbl">Anything we should know?</span><textarea class="field" id="bf-note" rows="3"></textarea></label>
        <button class="pill mag" style="width:100%;justify-content:center">{e(b["form_btn"])} {ic("arrow",18)}</button>
      </form>
      <div class="done" aria-live="polite">
        <span style="color:var(--accent-ink)">{ic("check",44)}</span>
        <h3>Request received.</h3>
        <p class="muted">This is a design preview, so nothing was sent. On the live site, the request would go straight to {e(b["name"])}.</p>
      </div>
    </div></div>
  </div>
</section>

<section class="pad" id="visit" style="padding-top:0">
  <div class="wrap visit">
    <div data-from="left">
      <p class="eyebrow">Visit</p>
      <h2 class="head2 rise" style="margin-bottom:1.4rem"><span class="line"><span>Find us in</span></span><span class="line"><span class="soft">{e(b["city"])}.</span></span></h2>
      <div class="vrow">{ic("pin",22)}<div><b>Address</b><span class="muted">{e(b["address"])}</span></div></div>
      <div class="vrow">{ic("phone",22)}<div><b>Phone</b><a class="muted" href="tel:{tel}">{e(b["phone_disp"])}</a></div></div>
      <div class="vrow">{ic("clock",22)}<div><b>Hours</b><span class="muted">The shop's current opening hours go here.</span></div></div>
    </div>
    <iframe class="map" data-from="right" title="Map of {e(b["address"])}" src="https://maps.google.com/maps?q={mapq}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>
</main>

<section class="on-dark pad close-cta" id="codebrisk">
  <div class="wrap">
    <p class="eyebrow">About this design</p>
    <h2 class="rise"><span class="line"><span>Want this website?</span></span><span class="line"><span class="soft">Let's make it yours.</span></span></h2>
    <p class="muted" style="max-width:34em;margin:1.6rem auto 0">Codebrisk designed this concept for {e(b["name"])}. We can finish it with your own photos, hours and services, and add {e(b["feature_words"])}.</p>
    <div class="ctas" style="justify-content:center"><a class="pill mag" href="https://codebrisk.com">Talk to Codebrisk {ic("arrow",18)}</a></div>
    <div class="contacts"><a href="tel:+19294774117">+1 (929) 477-4117</a><a href="mailto:rizwan@codebrisk.com">rizwan@codebrisk.com</a></div>
    <div class="foot"><span>Design concept by Codebrisk. {e(b["name"])} has not approved or endorsed this page.</span><span>Stock photos and video from Pexels.</span></div>
  </div>
</section>

<div class="grain" aria-hidden="true"></div>
<script src="https://unpkg.com/lenis@1.1.13/dist/lenis.min.js"></script>
<script>{JS}</script>
</body>
</html>
'''

INP = 'class="field"'
B = [
 dict(slug="comfortable-climates", name="Comfortable Climates Heating & Air", short="Comfortable Climates", city="Kokomo", tag="Heating and air in Kokomo, Indiana",
  phone="765-461-1930", phone_disp="(765) 461-1930", address="2100 N Armstrong St, Kokomo, IN", rating="5.0", reviews="132",
  pal={"dark":"#0F3D47","light":"#F4F8FA","accent":"#F59E7B","accent-ink":"#B5502D","accent-dark":"#F59E7B","btn":"#F59E7B","btn-ink":"#0F3D47","line":"#CFE0E4","shadow":"rgba(15,61,71,.55)","grade":"#2f8696"},
  hero={"video":"https://videos.pexels.com/video-files/41269610/17681994_2560_1440_24fps.mp4","poster":px(5463575,1600)},
  eyebrow="Kokomo, Indiana · Heating and air", h1=["Warm in January.","Cool in July.","One call away."],
  intro="Furnace and AC repair, new systems and seasonal tune-ups for Kokomo homes, with a service visit you can book online in under a minute.",
  cta="Book a service visit", cta_short="Book a visit",
  proof=["Rated by Kokomo.","A 5.0 average."], proof_text="132 Google reviews with a 5.0 average. Read what neighbors say, then book your visit online.",
  fig3="Online booking with this site",
  svc_title=["Six services.","One local team."], svc_text="Repairs, installs and upkeep for furnaces, heat pumps and central air.",
  services=[("Furnace repair","Fast diagnosis when the heat stops on a cold night."),("AC repair","Cold air back before summer settles into the house."),("New system installs","The right size and efficiency for your home and budget."),("Seasonal tune-ups","Spring and fall checkups that catch small problems early."),("Maintenance plans","Two visits a year and priority scheduling."),("Light commercial","Service for shops and offices that can't afford downtime.")],
  feat=dict(nav="Comfort plan", eyebrow="Comfort plan", title=["Two tune-ups a year.","Booked for you."], text="Customers join the maintenance plan online and get a reminder before every visit. Plan details and price are set by you.",
   ticks=["Online sign-up and secure payment","Reminders by text before each visit","A visit history for every home"], img=px(5463575,1100), alt="Technician servicing an outdoor air conditioning unit",
   ui_label="Comfort plan", ui_title="Fall tune-up booked", ui_step=3, ui_text="Sample of the reminder customers would see."),
  marquee=["Furnace repair","AC repair","Heat pumps","Tune-ups","New systems","Maintenance plans"],
  form_title=["Book a visit.","It takes a minute."], form_text="Pick what you need and a day that suits you. The team calls to confirm a time.",
  chip_label="What do you need?", chips=["Heating repair","AC repair","Tune-up","New system quote","Maintenance plan"], form_btn="Request my visit",
  feature_words="online booking, a maintenance plan sign-up and tune-up reminders"),

 dict(slug="billys-auto-repair", name="Billy's Auto Repair", short="Billy's Auto Repair", city="Wichita Falls", tag="Auto repair in Wichita Falls, Texas",
  phone="940-733-1559", phone_disp="(940) 733-1559", address="5000 Old Jacksboro Hwy, Wichita Falls, TX", rating="4.5", reviews="189",
  pal={"dark":"#1C1C1C","light":"#EDE6D8","accent":"#B3261E","accent-ink":"#B3261E","accent-dark":"#EA5A4F","btn":"#B3261E","btn-ink":"#FFFFFF","line":"#D6CCBA","shadow":"rgba(28,28,28,.6)","grade":"#7a3a32"},
  hero={"img":px(7006667,2200)},
  eyebrow="Wichita Falls, Texas · Auto repair", h1=["Back on the road.","Fixed right.","Explained plainly."],
  intro="Diagnostics, brakes, AC and everyday repairs for cars and trucks, with appointment requests you can send any time.",
  cta="Request an appointment", cta_short="Book now",
  proof=["189 reviews.","From local drivers."], proof_text="Rated 4.5 on Google by 189 drivers. Read what they say, then request an appointment in a minute.",
  fig3="Appointment requests with this site",
  svc_title=["What we fix.","Cars and trucks."], svc_text="From a check-engine light to a full brake job.",
  services=[("Check-engine diagnostics","The cause found and explained before work starts."),("Brakes","Pads, rotors and fluid, with a straight answer."),("Auto AC","Texas heat is no joke. Cold air back fast."),("Oil and fluids","Quick changes and checks between bigger jobs."),("Batteries and electrical","Starting, charging and wiring problems."),("Trucks and SUVs","Work trucks and family haulers alike.")],
  feat=dict(nav="Repair updates", eyebrow="Repair updates", title=["Know where your truck is.","Without calling."], text="Customers get a text at each stage, from inspection to ready for pickup, and approve the quote from their phone.",
   ticks=["Text updates at every stage","Quotes approved from a phone","Photos of worn parts, sent with the quote"], img=px(7018497,1100), alt="Mechanic at work in a dark garage",
   ui_label="Repair status", ui_title="Quote ready to approve", ui_step=2, ui_text="Sample of the update a customer would get."),
  marquee=["Diagnostics","Brakes","Auto AC","Oil changes","Electrical","Trucks"],
  form_title=["Book your repair.","Day or night."], form_text="Tell us about your vehicle and what you're noticing. The shop calls to confirm a time.",
  chip_label="What do you need?", chips=["Not sure yet","Brakes","AC","Oil change","Electrical","Other"], form_btn="Request appointment",
  extra=f'<label><span class="lbl">Vehicle</span><input {INP} id="bf-veh" placeholder="e.g. 2015 Ford F-150"></label>',
  feature_words="appointment requests, text updates while the vehicle is in the shop, and review highlights"),

 dict(slug="wilsons-garage", name="Wilson's Garage", short="Wilson's Garage", city="Decatur", tag="Neighborhood auto repair in Decatur, Illinois",
  phone="217-424-0660", phone_disp="(217) 424-0660", address="1335 N 21st St, Decatur, IL", rating="4.8", reviews="61",
  pal={"dark":"#3F5228","light":"#F5E8D9","accent":"#D8492E","accent-ink":"#A9361F","accent-dark":"#F7B9A3","btn":"#BE3D27","btn-ink":"#FFFFFF","line":"#E2CFB8","shadow":"rgba(46,60,29,.5)","grade":"#6f7d4f"},
  hero={"img":px(8470679,2200)},
  eyebrow="Decatur, Illinois · Auto repair", h1=["Your neighborhood","garage,","now online."],
  intro="Dependable repairs and maintenance from people who know your car, with visit requests and your car's service history in one place.",
  cta="Request a visit", cta_short="Request a visit",
  proof=["Rated 4.8.","By 61 neighbors."], proof_text="61 Google reviews with a 4.8 average. Read them, then request a visit online.",
  fig3="Visit requests with this site",
  svc_title=["Everything","your car needs."], svc_text="Routine care and repairs for the cars Decatur drives every day.",
  services=[("Scheduled maintenance","Oil, filters and fluids on your car's schedule."),("Diagnostics","Warning lights and noises tracked down."),("Brakes and tires","Stopping power and grip you can count on."),("Heating and AC","Comfortable in January and in July."),("Electrical","Batteries, alternators, starters and wiring."),("General repair","Belts, hoses, exhaust and the rest.")],
  feat=dict(nav="Service history", eyebrow="Service history", title=["Every visit, saved.","For every car."], text="Each customer gets a simple page with their car's past work and what's due next, so nothing gets forgotten.",
   ticks=["Past repairs and invoices in one place","Reminders when service is due","Visit requests in two taps"], img=px(8478239,1100), alt="Mechanic working in an engine bay",
   ui_label="2014 Honda Civic", ui_title="Oil change due in May", ui_step=3, ui_text="Sample of a customer's service history page."),
  marquee=["Maintenance","Diagnostics","Brakes","Tires","Heating and AC","Electrical"],
  form_title=["Request a visit.","We'll call you back."], form_text="Tell us about your car and what you need. The shop calls back to set a time.",
  chip_label="What do you need?", chips=["Maintenance","Diagnosis","Brakes or tires","Heating or AC","Other"], form_btn="Send request",
  extra=f'<label><span class="lbl">Vehicle</span><input {INP} id="bf-veh" placeholder="Year, make and model"></label>',
  feature_words="visit requests and a service history page for every customer's car"),

 dict(slug="fleener-roberts-automotive", name="Fleener & Roberts Automotive", short="Fleener & Roberts", city="Decatur", tag="Full-service auto repair on North Main",
  phone="217-877-8206", phone_disp="(217) 877-8206", address="2740 N Main St, Decatur, IL", rating="4.2", reviews="79",
  pal={"dark":"#14213D","light":"#E7E3DC","accent":"#7A1F2B","accent-ink":"#7A1F2B","accent-dark":"#E07A86","btn":"#7A1F2B","btn-ink":"#FFFFFF","line":"#CFC8BC","shadow":"rgba(20,33,61,.55)","grade":"#3b5079"},
  hero={"img":px(12185933,2200)},
  eyebrow="Decatur, Illinois · North Main Street", h1=["Full-service repair.","Booked online.","Tracked to pickup."],
  intro="Diagnostics, engine work, brakes and maintenance, with online booking and updates while your car is in the shop.",
  cta="Book a service", cta_short="Book online",
  proof=["Rated 4.2.","By 79 customers."], proof_text="Read the Google reviews, then book your service online and follow it to pickup.",
  fig3="Online booking with this site",
  svc_title=["Full-service","auto repair."], svc_text="Modern diagnostic tools and experienced hands for every make.",
  services=[("Computer diagnostics","Scan tools that find the problem quickly."),("Engine and transmission","From tune-ups to major repairs."),("Brakes and suspension","Safety work, done carefully."),("Maintenance","Oil changes and factory-schedule service."),("Heating and AC","Climate control diagnosis and repair."),("Electrical","Batteries, charging and starting systems.")],
  feat=dict(nav="Repair status", eyebrow="Repair status", title=["See every step.","From your phone."], text="Customers follow their car from inspection to ready for pickup, and approve the estimate without a phone call.",
   ticks=["Live status at each step","Estimates approved online","A message the moment it's ready"], img=px(8986130,1100), alt="Car raised on a lift in a repair shop",
   ui_label="Your car", ui_title="Inspection done", ui_step=2, ui_text="Sample of the status page a customer would see."),
  marquee=["Diagnostics","Engine","Transmission","Brakes","Maintenance","Electrical"],
  form_title=["Book your service.","Pick a day."], form_text="Choose a service and a day. The shop confirms by phone.",
  chip_label="Which service?", chips=["Diagnosis","Maintenance","Brakes","Engine","Electrical","Other"], form_btn="Book my service",
  extra=f'<label><span class="lbl">Vehicle</span><input {INP} id="bf-veh" placeholder="Year, make and model"></label>',
  feature_words="online booking, repair status updates and a web address of your own again"),

 dict(slug="honey-creek-collision", name="Honey Creek Collision & Custom Paint", short="Honey Creek Collision", city="Terre Haute", tag="Collision and custom paint in Terre Haute",
  phone="812-232-9735", phone_disp="(812) 232-9735", address="60 W Johnson Dr, Terre Haute, IN 47802", rating="4.4", reviews="216",
  pal={"dark":"#172D4D","light":"#F4F1EA","accent":"#B58A45","accent-ink":"#7E5C22","accent-dark":"#C9A05C","btn":"#C9A05C","btn-ink":"#172D4D","line":"#DED6C6","shadow":"rgba(23,45,77,.55)","grade":"#3d5a85"},
  hero={"video":"https://videos.pexels.com/video-files/8470698/8470698-hd_1920_1080_25fps.mp4","poster":px(14615263,1600)},
  eyebrow="Terre Haute, Indiana · Collision and paint", h1=["Collision repair","that looks like","it never happened."],
  intro="Paint, body and frame repair. Send a few photos of the damage from your phone and get your estimate started today.",
  cta="Start a photo estimate", cta_short="Photo estimate",
  proof=["216 reviews.","And counting."], proof_text="Terre Haute drivers have left 216 reviews on Google. Read them, then start your estimate in a minute.",
  fig3="Photo estimates with this site",
  svc_title=["Paint, body","and frame."], svc_text="From a scraped bumper to structural repair, finished to match.",
  services=[("Paint and refinish","Matched color and a clean finish from modern paint booths."),("Collision repair","All the damage found and repaired, not just what shows."),("Frame straightening","Computerized measuring for accurate structural work."),("Insurance claims","Estimates and supplements sent to your insurer."),("Photo estimates","Start your estimate online with a few pictures."),("Custom paint","Custom colors and finishes for cars that stand out.")],
  feat=dict(nav="Photo estimates", eyebrow="Photo estimates", title=["Snap the damage.","We'll take it from there."], text="Customers upload photos and insurance details from their phone. The shop reviews them and calls back with next steps.",
   ticks=["Photos uploaded from any phone","Insurance details captured up front","Claim status updates until pickup"], img=px(14615263,1100), alt="Spray gun painting a car panel in a paint booth",
   ui_label="Estimate", ui_title="3 photos received", ui_step=1, ui_text="Sample of what the shop would see."),
  marquee=["Collision repair","Paint and refinish","Frame straightening","Insurance claims","Custom paint"],
  form_title=["Start your estimate.","Photos welcome."], form_text="Add photos of the damage and your insurance details. The shop reviews them and calls you back.",
  chip_label="What happened?", chips=["Collision","Scratch or dent","Hail damage","Custom paint","Other"], form_btn="Send for estimate",
  extra=f'<div class="grid2"><label><span class="lbl">Vehicle</span><input {INP} id="bf-veh" placeholder="Year, make and model"></label><label><span class="lbl">Insurance company</span><input {INP} id="bf-ins" placeholder="If you have a claim"></label></div><label class="drop">{ic("camera",26)}<span>Add photos of the damage<br><span class="muted" style="font-weight:500;font-size:.9375rem">Tap to choose from your phone</span></span><input id="bf-photos" type="file" accept="image/*" multiple style="position:absolute;opacity:0;width:1px;height:1px"></label>',
  feature_words="photo estimates, claim status updates and a before-and-after gallery"),
]

for b in B:
    open(os.path.join(OUT, b["slug"] + ".html"), "w").write(page(b))

cards = "".join(f'<a href="{b["slug"]}.html" style="display:block;padding:1.6rem;border-radius:22px;background:{b["pal"]["dark"]};color:{b["pal"]["light"]};text-decoration:none;border:2px solid {b["pal"]["accent"]};box-shadow:0 30px 60px -20px rgba(0,0,0,.45)"><b style="display:block;font-size:1.3rem;line-height:1.2">{e(b["name"])}</b><span style="display:block;margin-top:.4rem;color:{b["pal"]["accent-dark"]};font-weight:600">{e(b["city"])}</span></a>' for b in B)
open(os.path.join(OUT, "index.html"), "w").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Codebrisk design concepts</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;700;800&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F4F8FA;color:#0F3D47;font:500 1.125rem/1.6 Montserrat,system-ui,sans-serif}}main{{max-width:1080px;margin:auto;padding:5rem max(5vw,20px)}}h1{{font-size:clamp(2.4rem,5vw,3.6rem);line-height:1.05;margin:0}}.g{{display:grid;gap:1.2rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));margin-top:2.6rem}}</style></head>
<body><main><h1>Website design concepts<br><span style="font-weight:400;color:#B5502D">by Codebrisk.</span></h1><p style="max-width:36em">Concept homepages for five local businesses. None of these are the businesses' official websites.</p><div class="g">{cards}</div></main></body></html>''')
open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
print("ok")
