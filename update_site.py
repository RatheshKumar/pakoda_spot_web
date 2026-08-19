import sys

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Update Hero Left
html = html.replace(
    """<div class="hero-left">
      <div class="hero-kicker sr">Koramangala &bull; Bengaluru</div>
      <h1 class="hero-headline sr" style="transition-delay:0.06s">
        <span class="hl-yellow">PAKKODA</span><br />
        <span class="word-spot hl-red">SPOT</span>
      </h1>
      <p class="hero-sub sr" style="transition-delay:0.13s">
        <strong>Fried Chicken Done Right.</strong><br />
        Crispy. Bold. Unapologetically good.
      </p>""",
    """<div class="hero-left">
      <div class="hero-kicker sr">Beach Road &bull; Nagercoil</div>
      <h1 class="hero-headline sr" style="transition-delay:0.06s">
        <span class="hl-yellow">PAKKODA</span><br />
        <span class="word-spot hl-red">SPOT</span>
      </h1>
      <p class="hero-sub sr" style="transition-delay:0.13s">
        <strong>Crispy &bull; Fresh &bull; Flavorful</strong><br />
        Freshly Marinated &amp; Fried to Perfection.
      </p>"""
)

# 2. Update Hero Right
html = html.replace(
    """<div class="hero-right">
      <div class="hero-blob" aria-hidden="true"></div>
      <div class="hero-badge" aria-hidden="true">CRISPY<br />EVERYDAY</div>
      <img class="hero-mascot sr-pop" src="rooster.png" alt="Pakkoda Spot rooster mascot — a bold cartoon rooster in chef apron holding a fried chicken bucket" style="transition-delay:0.1s" />
    </div>""",
    """<div class="hero-right" style="padding-top: 5rem;">
      <div class="hero-blob" aria-hidden="true"></div>
      <div class="hero-badge" aria-hidden="true" style="top: 2rem; right: 2rem;">TASTE<br />BRINGS<br />YOU BACK</div>
      <video class="hero-mascot sr-pop" src="video_1.mp4" autoplay loop muted playsinline style="border-radius:12px; border:4px solid var(--yellow); box-shadow: 0 0 40px rgba(240,168,0,0.3); transition-delay:0.1s; object-fit: cover; width: 100%; aspect-ratio: 4/5;"></video>
    </div>"""
)

# 3. Update Ticker
html = html.replace(
    """        <span class="ticker-item">CHICKEN BUCKET</span><span class="ticker-sep">★</span>
        <span class="ticker-item">SPICY WINGS</span><span class="ticker-sep">★</span>
        <span class="ticker-item">PAKKODA COMBO</span><span class="ticker-sep">★</span>
        <span class="ticker-item">CRISPY STRIPS</span><span class="ticker-sep">★</span>
        <span class="ticker-item">HOT &amp; SPICY</span><span class="ticker-sep">★</span>
        <span class="ticker-item">CHICKEN BUCKET</span><span class="ticker-sep">★</span>
        <span class="ticker-item">SPICY WINGS</span><span class="ticker-sep">★</span>
        <span class="ticker-item">PAKKODA COMBO</span><span class="ticker-sep">★</span>
        <span class="ticker-item">CRISPY STRIPS</span><span class="ticker-sep">★</span>
        <span class="ticker-item">HOT &amp; SPICY</span><span class="ticker-sep">★</span>""",
    """        <span class="ticker-item">CHICKEN PAKODA</span><span class="ticker-sep">★</span>
        <span class="ticker-item">LEG PIECE</span><span class="ticker-sep">★</span>
        <span class="ticker-item">LOLLIPOP</span><span class="ticker-sep">★</span>
        <span class="ticker-item">CHICKEN PAKODA</span><span class="ticker-sep">★</span>
        <span class="ticker-item">LEG PIECE</span><span class="ticker-sep">★</span>
        <span class="ticker-item">LOLLIPOP</span><span class="ticker-sep">★</span>
        <span class="ticker-item">CHICKEN PAKODA</span><span class="ticker-sep">★</span>
        <span class="ticker-item">LEG PIECE</span><span class="ticker-sep">★</span>
        <span class="ticker-item">LOLLIPOP</span><span class="ticker-sep">★</span>"""
)

# 4. Update About Content
html = html.replace(
    """<div class="about-mascot-wrap sr-left">
      <div class="about-mascot-frame">
        <img class="about-mascot-img" src="rooster.png" alt="Pakkoda Spot mascot — bold rooster character representing the brand" loading="lazy" />
      </div>
    </div>""",
    """<div class="about-mascot-wrap sr-left">
      <div class="about-mascot-frame">
        <img class="about-mascot-img" src="img_story.png" alt="Pakkoda Spot - Taste brings you back" loading="lazy" style="aspect-ratio: 1; object-fit: cover;" />
      </div>
    </div>"""
)

html = html.replace(
    """It started with one kadai, one recipe, and a rooster with attitude. We wanted to bring the kind of fried chicken that stops you mid-bite — the crunch you hear across the table, the flavour that keeps you coming back.
      </p>
      <p class="about-body sr" style="transition-delay:0.22s">
        No freezer-to-fryer shortcuts. Every piece is marinated overnight and fried fresh to order. We""",
    """Taste brings you back ❤️. We serve the kind of fried chicken that stops you mid-bite — the crunch you hear across the table, the flavour that keeps you coming back.
      </p>
      <p class="about-body sr" style="transition-delay:0.22s">
        Freshly Marinated &amp; Fried to Perfection. No shortcuts. Every piece is marinated overnight and fried fresh to order. We"""
)

# 5. Update Contact Address
html = html.replace(
    """[Shop No.], [Street Name]<br />
          Koramangala, Bengaluru — 560 095""",
    """Beach road junction, Camp road<br />
          Nagercoil — 629001"""
)

# 6. Update Gallery (to videos)
html = html.replace(
    """<div class="gal-item gal-item--tall sr-left">
        <div class="gal-placeholder">
          <div class="gal-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M16 56l8-24h32l8 24" stroke="#F0A800" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M28 56V40a12 12 0 0124 0v16" stroke="#F0A800" stroke-width="3" stroke-linecap="round"/><rect x="8" y="52" width="64" height="8" rx="3" stroke="#A81800" stroke-width="3"/></svg>
          </div>
        </div>
        <div class="gal-overlay">
          <span class="gal-caption">Classic Bucket</span>
        </div>
      </div>""",
    """<div class="gal-item gal-item--tall sr-left">
        <video src="video_2.mp4" autoplay loop muted playsinline style="width: 100%; height: 100%; object-fit: cover;"></video>
        <div class="gal-overlay">
          <span class="gal-caption">Freshly Fried</span>
        </div>
      </div>"""
)

html = html.replace(
    """<div class="gal-item sr" style="transition-delay:0.1s">
        <div class="gal-placeholder">
          <div class="gal-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M18 60c6-16 22-32 44-28" stroke="#F0A800" stroke-width="3" stroke-linecap="round"/><path d="M18 60c4-10 14-24 30-28" stroke="#A81800" stroke-width="2.5" stroke-linecap="round"/></svg>
          </div>
        </div>
        <div class="gal-overlay"><span class="gal-caption">Spicy Wings</span></div>
      </div>""",
    """<div class="gal-item sr" style="transition-delay:0.1s">
        <video src="video_3.mp4" autoplay loop muted playsinline style="width: 100%; height: 100%; object-fit: cover;"></video>
        <div class="gal-overlay"><span class="gal-caption">Crispy Lollipop</span></div>
      </div>"""
)

html = html.replace(
    """<div class="gal-item sr" style="transition-delay:0.18s">
        <div class="gal-placeholder">
          <div class="gal-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M28 60l6-24h12l6 24" stroke="#F0A800" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="14" y="56" width="52" height="8" rx="3" stroke="#A81800" stroke-width="3"/></svg>
          </div>
        </div>
        <div class="gal-overlay"><span class="gal-caption">Masala Fries</span></div>
      </div>""",
    """<div class="gal-item sr" style="transition-delay:0.18s">
        <video src="video_4.mp4" autoplay loop muted playsinline style="width: 100%; height: 100%; object-fit: cover;"></video>
        <div class="gal-overlay"><span class="gal-caption">Leg Piece</span></div>
      </div>"""
)

html = html.replace(
    """<div class="gal-item gal-item--wide sr" style="transition-delay:0.14s">
        <div class="gal-placeholder">
          <div class="gal-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg"><rect x="16" y="44" width="48" height="20" rx="4" stroke="#F0A800" stroke-width="3"/><path d="M28 44V32a12 12 0 0124 0v12" stroke="#F0A800" stroke-width="3" stroke-linecap="round"/><circle cx="40" cy="24" r="10" stroke="#A81800" stroke-width="2.5"/></svg>
          </div>
        </div>
        <div class="gal-overlay"><span class="gal-caption">Pakkoda Combo</span></div>
      </div>""",
    """<div class="gal-item gal-item--wide sr" style="transition-delay:0.14s">
        <video src="video_5.mp4" autoplay loop muted playsinline style="width: 100%; height: 100%; object-fit: cover;"></video>
        <div class="gal-overlay"><span class="gal-caption">Hot & Flavorful</span></div>
      </div>"""
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("HTML updated.")
