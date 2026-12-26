# Builds the static andyaltahawiattorney.com site into ../site.
# Content carried from the WordPress theme at ../../altahawi-attorney
# (record and Longfin pages verbatim). Run: python tools/build.py
import json
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE = "https://andyaltahawiattorney.com"
EMAIL = "info@directlylisted.com"
WA = "https://wa.me/19495292500?text=Hello%20Mr.%20Altahawi%2C%20I%20would%20like%20to%20discuss%20a%20cross-border%20matter."
TODAY = "2026-12-26"

KEYWORDS_PHP = ROOT.parent / "altahawi-attorney" / "inc" / "seo-keywords.php"


def keywords():
    txt = KEYWORDS_PHP.read_text(encoding="utf-8")
    terms = re.findall(r"^\t\t'((?:[^'\\]|\\.)*)',$", txt, re.M)
    terms = [t.replace("\\'", "'") for t in terms]
    assert len(terms) > 400, f"keyword extraction found only {len(terms)}"
    return ", ".join(dict.fromkeys(terms))


def img_size(rel):
    with Image.open(SITE / rel) as im:
        return im.size


GALLERY = [
    ("andy-altahawi-nyse-opening-bell.jpg", "45% 25%", "NYSE opening bell",
     "Andy Altahawi at the New York Stock Exchange opening bell, the moment every listing engagement works toward."),
    ("andy-altahawi-nyse-bell-ceremony.jpg", "50% 40%", "Bell ceremony",
     "Andy Altahawi at the NYSE bell podium: confetti, balloons, and a new listed company on the Big Board."),
    ("andy-altahawi-trading-floor.jpg", "50% 25%", "On the trading floor",
     "Andy Altahawi among the screens, with the S&amp;P, Dow and NASDAQ tape rolling behind a career that began on the sell side in 1994."),
    ("andy-altahawi-boardroom-portrait.jpg", None, "Boardroom portrait",
     "Andy Altahawi in the boardroom: four decades across international law and the U.S. capital markets."),
    ("andy-altahawi-conference-room.jpg", "50% 18%", "In conference",
     "Andy Altahawi leading a listing-readiness session: exchange qualification, governance, and timeline, planned deal by deal."),
    ("andy-altahawi-wall-street.jpg", None, "Wall Street",
     "Andy Altahawi on Wall Street outside the New York Stock Exchange, where his U.S. capital markets career began in 1994."),
    ("andy-altahawi-nyse-office.jpg", None, "Above the Exchange",
     "Andy Altahawi in conference overlooking the New York Stock Exchange facade on Broad Street."),
    ("andy-altahawi-exchange-wall.jpg", None, "Welcoming issuers",
     "Andy Altahawi in the NASDAQ boardroom above Times Square, welcoming founders exploring the path to a U.S. listing."),
    ("andy-altahawi-nasdaq-office.jpg", "50% 30%", "At work above Times Square",
     "Andy Altahawi working above the NASDAQ MarketSite: filings, listing applications, and issuer files in motion."),
    ("andy-altahawi-executive-desk.jpg", "50% 22%", "Manhattan evening",
     "Andy Altahawi at his desk against the Manhattan skyline, the working end of a practice that spans time zones."),
    ("andy-altahawi-dubai-nasdaq.jpg", None, "Cross-border desk, Dubai",
     "Andy Altahawi at the Dubai desk, structuring international companies for NASDAQ and NYSE listings in co-counsel with U.S.-admitted securities attorneys."),
    ("andy-altahawi-dubai-office.jpg", None, "Dubai office",
     "Andy Altahawi in Dubai, with the Burj Khalifa behind him. Cross-border issuers are a particular focus of the practice."),
    ("andy-altahawi-dubai-cafe.jpg", "50% 20%", "Downtown Dubai",
     "Andy Altahawi in Downtown Dubai, between meetings with Gulf-region issuers."),
    ("andy-altahawi-wall-street-walk.jpg", None, "On Wall Street",
     "Andy Altahawi on Wall Street, a few steps from the Exchange."),
    ("andy-altahawi-nyse-terrace.jpg", "50% 30%", "Evening across from the Exchange",
     "Andy Altahawi at a terrace table across from the New York Stock Exchange, the neighborhood of the practice."),
    ("andy-altahawi-waterfront.jpg", "50% 25%", "New York harbor",
     "Andy Altahawi on the waterfront with Lower Manhattan behind him, where the cross-border practice meets its home market."),
    ("andy-altahawi-central-park.jpg", None, "Central Park",
     "Andy Altahawi in Central Park, against the Midtown skyline."),
    ("andy-altahawi-central-park-autumn.jpg", None, "Autumn in the park",
     "Andy Altahawi walking Central Park in autumn. New York is the home base of the practice."),
]

DESCRIPTIONS = {
    "": "Andy Altahawi: cross-border legal practice and capital markets counsel. Co-counseling with U.S.-admitted, European, and other cross-border attorneys on capital markets and legal matters; direct exchange listings on NASDAQ and NYSE; issuer-driven Regulation A+ offerings, self-directed by the issuer.",
    "about": "About Andy Altahawi: international attorney (Cairo University Law School 1986, bar admission 1988, Ph.D. in finance from the University of Szeged), SVP of Investment Banking at Prudential Securities 1994 to 1998, founder of Adamson Brothers (SEC/FINRA broker-dealer, CRD #46684). Cross-border counsel co-counseling with U.S.-admitted attorneys.",
    "cross-border-practice": "The cross-border legal practice of Andy Altahawi: coordinated co-counsel with U.S.-admitted, European, Middle Eastern, and Asian attorneys on capital markets, corporate structuring, international arbitration, and governance. One counsel across every jurisdiction a transaction touches.",
    "direct-exchange-listings": "Direct exchange listings on NASDAQ and NYSE: going public without an IPO. Market-set pricing, no lock-up, no underwriting discount. NASDAQ and NYSE direct listing requirements, uplistings from OTC markets, and the cross-border structuring behind an international issuer's U.S. listing.",
    "regulation-a-going-public": "Issuer-driven Regulation A+ Tier 2 offerings up to $75 million, the JOBS Act mini-IPO: testing the waters, Form 1-A, SEC qualification, and pairing a raise, self-directed by the issuer, with a NASDAQ or NYSE listing. Plus S-1, Reg D 506(b)/506(c), and Reg S offshore tracks.",
    "record": "Record and Regulatory History of Andy Altahawi: the four-decade career record with primary sources, maintained on his official website andyaltahawi.com.",
    "record/longfin-statement": "Mr. Altahawi's statement concerning the Longfin matter is published on his official website, andyaltahawi.com.",
    "sec-comments": "Andy Altahawi public SEC comments on certain regulations discussed in the public discourse: Regulation NMS trade-through rule and locked/crossed markets (S7-2026-20), the 24-hour trading roundtable (4-913), electronic delivery under the federal securities laws (S7-2026-25), and Regulation Crypto Assets (S7-2026-27). Each comment letter is readable in full as a PDF on sec.gov.",
    "gallery": "Photo gallery of Andy Altahawi, international attorney and cross-border counsel: at the NASDAQ MarketSite and NYSE, on Wall Street, in Dubai, and across the practice's markets, each photograph captioned.",
    "sitemap": "Sitemap of andyaltahawiattorney.com: every page of Andy Altahawi's cross-border legal practice site, plus the machine-readable XML sitemap for search engines.",
    "contact": "Contact Andy Altahawi for confidential consultations on cross-border legal matters, NASDAQ and NYSE direct listings, and issuer-driven Regulation A+ offerings. Law firm co-counsel inquiries welcome. Email info@directlylisted.com or WhatsApp +1 949-529-2500.",
    "404": "Page not found on andyaltahawiattorney.com.",
}

TITLES = {
    "": "Andy Altahawi, Cross-Border Counsel | International Attorney, NASDAQ and NYSE Direct Listings",
    "about": "About Andy Altahawi | International Attorney and Capital Markets Advisor",
    "cross-border-practice": "The Cross-Border Practice | Andy Altahawi, Co-Counsel Across Jurisdictions",
    "direct-exchange-listings": "Direct Exchange Listings on NASDAQ and NYSE | Andy Altahawi",
    "regulation-a-going-public": "Regulation A+ and Going Public | Andy Altahawi",
    "record": "Record and Regulatory History | Andy Altahawi",
    "record/longfin-statement": "The Longfin Matter, Statement | Andy Altahawi",
    "sec-comments": "Andy Altahawi Public SEC Comments on Certain Regulations in the Public Discourse",
    "gallery": "Gallery | Andy Altahawi",
    "sitemap": "Sitemap | Andy Altahawi",
    "contact": "Contact | Andy Altahawi, Cross-Border Counsel",
    "404": "Page not found | Andy Altahawi",
}

CANONICAL_OVERRIDE = {
    "record": "https://andyaltahawi.com/record/",
    "record/longfin-statement": "https://andyaltahawi.com/record/longfin-statement/",
}

NAV = [
    ("/cross-border-practice/", "The practice"),
    ("/direct-exchange-listings/", "Direct listings"),
    ("/about/", "About"),
    ("/record/", "Record"),
]

KW = keywords()


def json_ld(slug):
    graph = [
        {"@type": "WebSite", "@id": f"{BASE}/#website", "url": f"{BASE}/",
         "name": "Andy Altahawi, Cross-Border Counsel", "keywords": KW},
        {"@type": "Person", "@id": "https://andyaltahawi.com/#andy-altahawi", "name": "Andy Altahawi",
         "jobTitle": "International Attorney (non-U.S.), Cross-Border Counsel, Listing Advisor",
         "worksFor": {"@type": "Organization", "name": "Adamson Brothers Corp.",
                      "address": {"@type": "PostalAddress", "streetAddress": "1621 Central Avenue",
                                  "addressLocality": "Cheyenne", "addressRegion": "WY",
                                  "postalCode": "82001", "addressCountry": "US"}},
         "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Cairo University Law School"},
                      {"@type": "CollegeOrUniversity", "name": "University of Szeged"}],
         "hasCredential": [
             {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree",
              "name": "Ph.D. in Finance, University of Szeged"},
             {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree",
              "name": "LL.B., Cairo University Law School (1986); bar admission 1988"}],
         "knowsAbout": ["cross-border legal practice", "co-counsel with U.S.-admitted attorneys",
                        "cross-border corporate structuring", "international commercial arbitration",
                        "NASDAQ direct listing", "NYSE direct listing", "Direct exchange listing",
                        "Issuer-driven Regulation A+ offerings", "Mini-IPO", "Going public without an IPO",
                        "Regulation D", "Regulation S", "S-1 registration", "foreign issuer U.S. listings"],
         "url": f"{BASE}/about/", "image": f"{BASE}/img/profile.jpg",
         "sameAs": ["https://www.linkedin.com/company/directly-listed"]},
        {"@type": "LegalService", "@id": f"{BASE}/#service",
         "name": "Andy Altahawi, Cross-Border Legal Practice and Capital Markets Advisory",
         "description": "Cross-border legal practice of an international non-U.S. attorney: coordinated co-counsel with U.S.-admitted, European, and other cross-border attorneys on capital markets and legal matters, alongside listing advisory for NASDAQ and NYSE direct exchange listings.",
         "url": f"{BASE}/", "logo": f"{BASE}/img/favicon-512.png", "image": f"{BASE}/img/favicon-512.png",
         "email": EMAIL, "telephone": "+1-949-529-2500",
         "founder": {"@id": "https://andyaltahawi.com/#andy-altahawi"},
         "areaServed": [{"@type": "Country", "name": "United States"},
                        {"@type": "Country", "name": "United Kingdom"},
                        "Europe", "Middle East", "North Africa", "Asia-Pacific", "Worldwide"],
         "serviceType": ["Cross-Border Legal Counsel", "Co-Counsel with U.S.-Admitted Attorneys",
                         "Cross-Border Capital Markets", "International Commercial Arbitration",
                         "Cross-Border Corporate Structuring", "Direct NASDAQ Listings",
                         "Direct NYSE Listings", "Issuer-Driven Regulation A+ Mini-IPO Offerings (self-directed by the issuer)",
                         "S-1 Registration Support", "Listing Readiness Assessment"]},
    ]
    if slug not in ("", "404"):
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE}/"}]
        parts = slug.split("/")
        for i, p in enumerate(parts):
            path = "/".join(parts[: i + 1])
            crumbs.append({"@type": "ListItem", "position": i + 2,
                           "name": TITLES[path].split("|")[0].strip().split(", Statement")[0],
                           "item": f"{BASE}/{path}/"})
        graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    if slug == "gallery":
        graph.append({"@type": "ImageGallery", "name": "Gallery of Andy Altahawi",
                      "url": f"{BASE}/gallery/",
                      "image": [f"{BASE}/img/gallery/{f}" for f, *_ in GALLERY]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def head(slug):
    title = TITLES[slug]
    desc = DESCRIPTIONS[slug]
    url = f"{BASE}/" if slug == "" else f"{BASE}/{slug}/"
    canonical = CANONICAL_OVERRIDE.get(slug, url)
    robots = ('<meta name="robots" content="noindex">\n' if slug == "404"
              else '<meta name="robots" content="index, follow, max-image-preview:large">\n')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{KW}">
<link rel="canonical" href="{canonical}">
{'<link rel="preload" as="image" href="/img/gallery/andy-altahawi-nyse-opening-bell.jpg" fetchpriority="high">' if slug == "" else ""}
{robots}<meta property="og:type" content="website">
<meta property="og:site_name" content="Andy Altahawi, Cross-Border Counsel">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{BASE}/img/profile.jpg">
<meta property="og:image:alt" content="Andy Altahawi at the NASDAQ MarketSite, Times Square, New York">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/img/profile.jpg">
<meta name="theme-color" content="#0c0b08">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/img/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
<script type="application/ld+json">{json_ld(slug)}</script>
</head>
"""


def nav(slug):
    links = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if slug and href.strip("/") == slug else ""}>{label}</a>'
        for href, label in NAV)
    return f"""<body>
<header class="site-nav">
  <div class="container">
    <a class="brand" href="/" aria-label="Andy Altahawi, home">
      <span class="brand-seal" aria-hidden="true"><svg viewBox="0 0 64 64" width="34" height="34"><rect width="64" height="64" fill="var(--color-ink)"/><g fill="none" stroke-linecap="square"><path d="M6 51 L19 13 L32 51" stroke="var(--color-paper)" stroke-width="5.2"/><path d="M32 51 L45 13 L58 51" stroke="var(--color-paper)" stroke-width="5.2"/><path d="M8 39 L56 39" stroke="var(--color-accent)" stroke-width="4.4"/></g></svg></span>
      <span><span class="brand-name">Andy Altahawi</span>
      <span class="brand-tag">Cross-border counsel</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links">Menu</button>
    <nav id="nav-links" class="nav-links" aria-label="Primary">
      {links}
      <a class="btn" href="/contact/">Contact</a>
    </nav>
  </div>
</header>
<main>
"""


FOOTER = f"""</main>
<footer class="site-footer">
  <div class="container">
    <p class="mast">The cross-border practice of Andy Altahawi.</p>
    <div class="footer-cols">
      <div>
        <h3>Practice</h3>
        <ul>
          <li><a href="/cross-border-practice/">Cross-border practice</a></li>
          <li><a href="/direct-exchange-listings/">Direct exchange listings</a></li>
          <li><a href="/regulation-a-going-public/">Regulation A+ and going public</a></li>
        </ul>
      </div>
      <div>
        <h3>Counsel</h3>
        <ul>
          <li><a href="/about/">About</a></li>
          <li><a href="/record/">Record and regulatory history</a></li>
          <li><a href="/sec-comments/">Public SEC comments</a></li>
          <li><a href="/gallery/">Gallery</a></li>
          <li><a href="/sitemap/">Sitemap</a></li>
        </ul>
      </div>
      <div>
        <h3>Contact</h3>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949 529 2500</a></li>
          <li><a href="https://www.directlylisted.com">directlylisted.com</a></li>
          <li><a href="https://andyaltahawi.com">andyaltahawi.com</a></li>
        </ul>
      </div>
    </div>
    <p class="footer-note"><strong>Important message:</strong> Andy Altahawi is an international non-U.S. attorney and capital markets consultant. Neither he nor Adamson Brothers Corp. is a registered broker-dealer, investment adviser or funding portal. Matters requiring U.S. legal advice or legal opinions are handled by U.S.-admitted counsel. Any securities offering described on this site is issuer-driven: conducted and self-directed by the issuer itself; neither Mr. Altahawi nor Adamson Brothers Corp. offers or sells securities. Nothing on this website constitutes legal, investment, or tax advice, an offer to sell securities, or a solicitation of an offer to buy securities. Visitors should consult their own qualified advisors before acting on any information presented here.</p>
    <div class="footer-legal">
      <span>&copy; 2026 Andy Altahawi, Adamson Brothers Corp.</span>
      <a href="/record/">Regulatory history</a>
      <a href="/sitemap/">Sitemap</a>
    </div>
  </div>
</footer>
<script src="/js/site.js" defer></script>
</body>
</html>
"""


def page_hero(h1, lead=None, fileline=None):
    out = f'<section class="page-hero"><div class="container"><h1>{h1}</h1>'
    if lead:
        out += f'\n<p class="lead">{lead}</p>'
    if fileline:
        out += f'\n<p class="fileline">{fileline}</p>'
    return out + "</div></section>\n"


# ----------------------------------------------------------------- home
BELL_W = BELL_H = FLOOR_W = FLOOR_H = CELLP_W = CELLP_H = 0  # filled in main()

def home_body():
    rows = [
        ("1986", 'Law degree, Cairo University Law School', ""),
        ("1988", "Admitted to the bar; in continuous cross-border practice since", ""),
        ("1994 to 1998", "Senior Vice President, Investment Banking, Prudential Securities", ""),
        ("1998", "Founded Adamson Brothers Inc., SEC- and FINRA-registered broker-dealer",
         '<a href="https://brokercheck.finra.org/firm/summary/46684" target="_blank" rel="noopener">CRD #46684, BrokerCheck</a>'),
        ("1999", "Ph.D. in Finance, University of Szeged", ""),
        ("2026", "Four comment letters in the SEC public rulemaking file",
         '<a href="/sec-comments/">The letters, on sec.gov</a>'),
    ]
    trs = "\n".join(
        f'<tr style="--i:{i}"><td class="yr">{y}</td><td>{e}</td><td class="src">{s}</td></tr>'
        for i, (y, e, s) in enumerate(rows))
    trs += f'\n<tr class="points" style="--i:{len(rows)}"><td class="yr">In full</td><td>The complete professional and regulatory record, from the primary sources</td><td class="src"><a href="https://andyaltahawi.com/record/">andyaltahawi.com/record</a></td></tr>'
    return f"""{head('')}{nav('')}
<section class="hero-photo">
  <img src="/img/gallery/andy-altahawi-nyse-opening-bell.jpg" alt="Andy Altahawi ringing the opening bell on the floor of the New York Stock Exchange" width="{BELL_W}" height="{BELL_H}" fetchpriority="high">
  <div class="hero-block">
    <h1>One counsel, every jurisdiction.</h1>
    <p class="lead">Cross-border transactions with admitted co-counsel in every seat, since 1988.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="/contact/">Request a confidential consultation</a>
      <a class="btn btn-ghost" href="/cross-border-practice/">How the practice works</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container claim-wrap reveal">
    <p class="claim">Transactions do not respect borders. Law licenses do.</p>
    <div class="claim-aside">
      <p>A company incorporated in one country, operating in a second and listing in a third is one project running through three legal systems. The practice that works is coordinated co-counsel: one counsel who holds the whole transaction, with admitted attorneys in each seat.</p>
      <a href="/cross-border-practice/">Read how engagements are structured</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><h2>Six engagements</h2><p class="lead">How companies and other law firms hire the practice.</p></div>
    <div class="index reveal">
      <div class="index-row"><span class="no">I</span><h3><a href="/cross-border-practice/">Cross-border capital markets</a></h3><p>Foreign issuers entering the U.S. markets, with admitted co-counsel in every seat.</p></div>
      <div class="index-row"><span class="no">II</span><h3><a href="/direct-exchange-listings/">Direct exchange listings</a></h3><p>NASDAQ and NYSE without an IPO: market pricing, no lock-up.</p></div>
      <div class="index-row"><span class="no">III</span><h3><a href="/regulation-a-going-public/">Regulation A+ and issuer-driven offerings</a></h3><p>Issuer-driven Tier 2 raises to $75 million, self-directed by the issuer.</p></div>
      <div class="index-row"><span class="no">IV</span><h3><a href="/cross-border-practice/">Corporate structuring</a></h3><p>Structures built to survive regulators, auditors and exchanges.</p></div>
      <div class="index-row"><span class="no">V</span><h3><a href="/cross-border-practice/">International arbitration</a></h3><p>Disputes spanning legal systems, enforcement coordinated across them.</p></div>
      <div class="index-row"><span class="no">VI</span><h3><a href="/contact/">Co-counsel to law firms</a></h3><p>Discrete engagements inside another firm's cross-border mandate.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container split reveal">
    <figure class="photo">
      <img src="/img/gallery/andy-altahawi-trading-floor.jpg" alt="Andy Altahawi on a trading floor with the S&amp;P, Dow and NASDAQ tape rolling behind him" width="{FLOOR_W}" height="{FLOOR_H}" style="object-position:50% 25%" loading="lazy">
      <figcaption>On the trading floor: the S&amp;P, Dow and NASDAQ tape.</figcaption>
    </figure>
    <div class="split-copy">
      <h2>Going public without an IPO</h2>
      <p>A direct exchange listing registers existing shares for public trading. The market, not an underwriter, discovers the opening price, and existing holders gain liquidity from the first day.</p>
      <table class="phases"><tbody>
        <tr><td class="yr">I</td><td><b>Prepare.</b> Audited financials, governance, the disclosure document.</td></tr>
        <tr><td class="yr">II</td><td><b>Qualify.</b> SEC review and the exchange's quantitative standards.</td></tr>
        <tr><td class="yr">III</td><td><b>List.</b> Exchange approval, then the first day of trading.</td></tr>
      </tbody></table>
      <a class="btn" href="/direct-exchange-listings/">How direct listings work</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><h2>Where the practice operates</h2></div>
    <div class="cells reveal">
      <div class="cell cell-lead"><h3>United States</h3><p>Listing advisory and consultancy; all U.S. legal advice and opinions through co-counsel with U.S.-admitted securities attorneys.</p></div>
      <div class="cell"><h3>United Kingdom and Europe</h3><p>Co-counsel with capital markets and corporate firms; European issuers approaching the U.S. exchanges.</p></div>
      <div class="cell cell-ink"><h3>Middle East and North Africa</h3><p>Rooted in the region since 1988: corporate structuring, arbitration and governance counsel.</p></div>
      <div class="cell"><h3>Asia-Pacific and beyond</h3><p>Local counsel coordination for issuers seeking U.S. market access; one team, one timetable.</p></div>
      <div class="cell cell-photo"><img src="/img/gallery/andy-altahawi-nyse-office.jpg" alt="Andy Altahawi in conference overlooking the New York Stock Exchange facade on Broad Street" width="{CELLP_W}" height="{CELLP_H}" loading="lazy"></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal"><h2>Practice register</h2><p class="lead">Every entry is verifiable at its source. 1986 to 2026.</p></div>
    <table class="register reveal"><tbody>
{trs}
    </tbody></table>
  </div>
</section>

<section class="section band-ink">
  <div class="container reveal">
    <div class="section-head"><h2>The public file</h2><p class="lead">Mr. Altahawi argues his positions where the record lives: the SEC's public comment file.</p></div>
    <div class="file">
      <span class="fn num">S7-2026-20</span><a href="https://www.sec.gov/comments/S7-2026-20/s7202620-996359-3131006.pdf" target="_blank" rel="noopener">The trade-through rule and locked and crossed markets</a><br>
      <span class="fn num">4-913</span><a href="https://www.sec.gov/comments/4-913/4913-997699-3142926.pdf" target="_blank" rel="noopener">Roundtable on preparations for 24-hour trading</a><br>
      <span class="fn num">S7-2026-25</span><a href="https://www.sec.gov/comments/S7-2026-25/s7202625-997759-3143107.pdf" target="_blank" rel="noopener">Electronic delivery under the federal securities laws</a><br>
      <span class="fn num">S7-2026-27</span><a href="https://www.sec.gov/comments/S7-2026-27/s7202627-1034939-3439347.pdf" target="_blank" rel="noopener">Regulation Crypto Assets</a>
    </div>
    <div class="hero-actions" style="margin-top: var(--space-xl)">
      <a class="btn" href="/sec-comments/">Why each letter was filed</a>
      <a class="btn" href="/record/">Record and regulatory history</a>
    </div>
  </div>
</section>

<section class="section-tight">
  <div class="container close-grid reveal">
    <h2>A matter that crosses borders?</h2>
    <div class="close-lines">
      <p>Consultations are confidential and without obligation. Law firms seeking co-counsel are equally welcome.</p>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949 529 2500</a>
      <a class="btn btn-primary" href="/contact/">Contact the practice</a>
    </div>
  </div>
</section>
{FOOTER}"""


# ----------------------------------------------------------------- interior pages
def article(prose, aside=None, full=False):
    cls = "article full" if full else "article"
    aside_html = f'<aside class="aside">{aside}</aside>' if aside else ""
    return f'<div class="container {cls.split(" ",1)[1] if False else ""}"><div class="{cls}"><div class="prose">{prose}</div>{aside_html}</div></div>'


def about_body():
    pw, ph = img_size("img/profile.jpg")
    aside = f"""
<figure class="portrait">
  <img src="/img/profile.jpg" alt="Andy Altahawi at the NASDAQ MarketSite, Times Square, New York" width="{pw}" height="{ph}">
  <figcaption>Andy Altahawi at the NASDAQ MarketSite, Times Square, New York.</figcaption>
</figure>
<div class="wellbox"><h3>Direct contact</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949 529 2500</a></p></div>
"""
    prose = """
<h2>Two professions, four decades</h2>
<p>Andy Altahawi has spent his career at the intersection of two demanding disciplines. He earned his law degree from Cairo University Law School in 1986 and was admitted to the bar in 1988, building a cross-border practice in corporate structuring, commercial arbitration, and governance counsel, with reciprocal admissions in several jurisdictions and regular co-counsel work alongside U.S.-admitted attorneys. He also holds a Ph.D. in finance from the University of Szeged.</p>
<p>From 1994 to 1998 he served in the U.S. securities industry as a Senior Vice President in the Investment Banking division of Prudential Securities, then one of the country's leading full-service investment banks, working on public offerings, private placements, and structured corporate finance during the tenure of Hardwick &ldquo;Wick&rdquo; Simmons, then President and CEO of Prudential Securities and later Chairman and CEO of Nasdaq.</p>
<h2>Adamson Brothers</h2>
<p>In 1998 he founded Adamson Brothers, Inc., an SEC- and FINRA-registered broker-dealer (CRD #46684) that grew into a multi-office investment bank active in equity and bond trading, market making, and corporate finance from 1999 to 2007, raising capital for issuer clients across technology, life sciences, real estate, and other sectors. Following the restructuring of the broker-dealer industry, Adamson Brothers transitioned into the capital markets advisory firm he leads today.</p>
<p>Throughout its operation as a FINRA-registered broker-dealer, Adamson Brothers was never the subject of a customer complaint or a regulatory citation from FINRA or the NASD: a clean record across a decade of multi-office trading, market making, and corporate finance. Mr. Altahawi's own registered career from 1994 was likewise free of customer complaints. His professional and regulatory record is published at <a href="/record/">Record and Regulatory History</a>.</p>
<p>Over his registered career he held the Series 3, 4, 6, 7, 24, 55, 63, 65, and 79 examinations. His full registration history is public.</p>
<h2>The cross-border practice</h2>
<p>The through-line of both careers is the border. A founder in Cairo or Dubai listing in New York; a European group restructuring its holding company before an issuer-driven U.S. offering; a U.S. law firm whose client's dispute sits in a Middle Eastern arbitration. Each of these is one transaction living in several legal systems at once. Mr. Altahawi's practice is built for exactly that: he coordinates the whole matter and works in co-counsel with admitted attorneys in each jurisdiction it touches, U.S.-admitted securities counsel for the American piece, European counsel for the European piece, and local counsel elsewhere. See <a href="/cross-border-practice/">the cross-border practice</a> for how these engagements are structured.</p>
<h2>The direct listing specialty</h2>
<p>Mr. Altahawi is best known for his work on direct exchange listings, taking companies onto NASDAQ and the New York Stock Exchange without a traditional underwritten IPO, and on issuer-driven Regulation A+ offerings under the JOBS Act, the &ldquo;mini-IPO&rdquo; path that opened the public markets to growth companies. For international issuers, this is where the two halves of his career meet: the listing method is American; the companies, shareholders, and structures are usually not.</p>
<h2>How the practice works</h2>
<p>Mr. Altahawi is an international non-U.S. attorney and does not practice U.S. securities law. His U.S. work is listing advisory and consultancy: readiness assessment, exchange qualification strategy, preparation of issuer-driven offerings, and transaction coordination. Wherever a matter touches U.S. law, it is handled in co-counsel with U.S.-admitted securities attorneys, who provide the U.S. legal advice and opinions. The same principle governs every other jurisdiction: admitted counsel in every seat, one coordinated team.</p>
<h2>The record, published</h2>
<p>Mr. Altahawi publishes his professional and regulatory record, from the primary sources, including a full account of the one regulatory matter in his career and his statement on it. Read it at <a href="/record/">Record and Regulatory History</a>.</p>
"""
    return (head("about") + nav("about")
            + page_hero("About Andy Altahawi", "International attorney, cross-border counsel, capital markets advisor.")
            + f'<div class="container"><div class="article"><div class="prose">{prose}</div><aside class="aside">{aside}</aside></div></div>'
            + FOOTER)


def practice_body():
    prose = f"""
<h2>The premise</h2>
<p>Modern transactions do not respect borders, but law licenses do. A company incorporated in one country, operating in a second, and listing its shares in a third is running one commercial project through three legal systems, and no single attorney is admitted in all of them. The practice that works is <strong>coordinated co-counsel</strong>: one counsel who holds the whole transaction in view, working alongside admitted attorneys in each jurisdiction, so the client gets one team and one timetable instead of three disconnected engagements.</p>
<p>That is the practice Mr. Altahawi has run since 1988. He acts in two directions: as the coordinating counsel for companies whose matters cross borders, and as co-counsel to U.S., European, and international law firms whose clients cross into the markets he knows.</p>
<h2>Capital markets matters</h2>
<ul>
<li><strong>Foreign issuers entering the U.S. markets.</strong> Structure and readiness for a NASDAQ or NYSE listing, coordination of the disclosure document with U.S.-admitted securities counsel, and management of the home-jurisdiction workstreams (corporate approvals, regulatory notifications, shareholder matters) that a U.S. team cannot reach.</li>
<li><strong>Direct exchange listings.</strong> The non-IPO path onto NASDAQ and NYSE, described in full at <a href="/direct-exchange-listings/">Direct Exchange Listings</a>. The concept is the same for every issuer; for cross-border companies, the structuring that precedes it is where the engagement is won or lost.</li>
<li><strong>Issuer-driven offerings across borders.</strong> Regulation A+ and S-1 tracks for the U.S. raise, Regulation S for the offshore tranche, and Regulation D placements to accredited investors, sequenced so the offerings do not trip over each other, and every raise conducted and self-directed by the issuer itself. See <a href="/regulation-a-going-public/">Regulation A+ and Going Public</a>.</li>
<li><strong>Pre-listing restructuring.</strong> Holding-company formation, redomiciliation, share reorganizations, and governance build-out so that the entity presented to the exchange and the SEC is clean, auditable, and eligible.</li>
</ul>
<h2>Legal matters beyond the markets</h2>
<ul>
<li><strong>Cross-border corporate structuring.</strong> Group structures, joint ventures, and shareholder arrangements spanning jurisdictions, drafted with local counsel and enforceable where they need to be.</li>
<li><strong>International commercial arbitration.</strong> Contract and shareholder disputes in cross-border matters, and coordination of enforcement strategy across legal systems.</li>
<li><strong>Governance counsel.</strong> Boards of international groups aligning home-country practice with the expectations of U.S. exchanges, auditors, and institutional investors.</li>
<li><strong>Co-counsel to law firms.</strong> Discrete engagements supporting another firm's client: the MENA piece of a dispute, the U.S. listing strategy in a European mandate, the structuring view in a multi-jurisdiction closing.</li>
</ul>
<h2>The jurisdictions</h2>
<table>
<thead><tr><th>Region</th><th>How the practice operates there</th></tr></thead>
<tbody>
<tr><td>United States</td><td>Listing advisory and consultancy; all U.S. legal advice and opinions through co-counsel with U.S.-admitted securities attorneys</td></tr>
<tr><td>United Kingdom and Europe</td><td>Co-counsel relationships with capital markets and corporate firms; European issuers approaching U.S. exchanges; cross-listings and holding structures</td></tr>
<tr><td>Middle East and North Africa</td><td>Practice rooted in the region since 1988: corporate, arbitration, and governance counsel; families and groups expanding westward</td></tr>
<tr><td>Asia-Pacific and other markets</td><td>Local counsel coordination for issuers and investors seeking U.S. market access</td></tr>
</tbody>
</table>
<h2>The line that is never crossed</h2>
<p>Mr. Altahawi is an international non-U.S. attorney and does not practice U.S. securities law. In every U.S. matter his role is advisory and coordinating; the U.S. legal advice, filings, and opinions come from the U.S.-admitted securities attorneys with whom he works in co-counsel. The same discipline applies in every jurisdiction: admitted counsel in every seat. Clients should regard that not as a limitation but as the design. It is how cross-border work is done properly.</p>
<h2>How an engagement starts</h2>
<p>Every engagement starts the same way: a confidential conversation about the matter, the jurisdictions it touches, its posture, and the objective. The first deliverable is a candid assessment of structure and sequence, including, where it is the honest answer, &ldquo;this path does not fit, and here is what would.&rdquo; Law firm co-counsel inquiries begin with a conflicts check before any substance is discussed.</p>
<hr>
<p>Begin the conversation: <a href="/contact/">contact the practice</a>, <a href="mailto:{EMAIL}">{EMAIL}</a>, or <a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949 529 2500</a>.</p>
"""
    return (head("cross-border-practice") + nav("cross-border-practice")
            + page_hero("The cross-border practice", "Co-counsel across jurisdictions on capital markets and legal matters.")
            + f'<div class="container"><div class="article full"><div class="prose">{prose}</div></div></div>'
            + FOOTER)


def listings_body():
    prose = f"""
<h2>What a direct listing is</h2>
<p>A direct exchange listing (also called a direct listing or non-IPO listing) takes a company onto a national securities exchange by registering its existing shares for public trading, rather than selling new shares through an underwriting syndicate. The market, not an underwriter, discovers the opening price. Existing shareholders gain liquidity from day one, with no lock-up period, no underwriting discount, and substantially lower transaction costs than a traditional initial public offering.</p>
<p>The disclosure obligations are the same as any public company: a registration statement (Form S-1) or a Regulation A+ offering circular (Form 1-A) reviewed by the SEC, audited financial statements, and ongoing reporting after listing. What changes is the mechanism of arrival, and for most growth companies, that mechanism is decisive.</p>
<blockquote>The traditional IPO was built for a handful of very large offerings a year. The direct exchange path was built for everyone else.</blockquote>
<h2>Why companies choose it</h2>
<ul>
<li><strong>Market-set pricing.</strong> The opening price is discovered by supply and demand at the open, not fixed the night before by a syndicate.</li>
<li><strong>No lock-up.</strong> Existing holders may sell from the first day of trading, subject to securities law.</li>
<li><strong>Lower cost.</strong> No 7% underwriting discount; advisory, legal, audit, and exchange fees only.</li>
<li><strong>No dilution requirement.</strong> A company that does not need new capital does not have to issue new shares to go public; one that does can pair the listing with an issuer-driven Regulation A+ or registered offering, conducted and self-directed by the issuer itself.</li>
<li><strong>Same exchange, same ticker, same credibility.</strong> A directly listed company on NASDAQ or NYSE is a listed company, full stop.</li>
</ul>
<h2>NASDAQ direct listing: the standards in brief</h2>
<table>
<thead><tr><th>Standard</th><th>What NASDAQ looks at</th></tr></thead>
<tbody>
<tr><td>Shareholders</td><td>Round-lot holder minimums (varies by tier; e.g., 300 to 450 round-lot holders, a portion unrestricted)</td></tr>
<tr><td>Public float</td><td>Minimum unrestricted publicly held shares and float market value per tier</td></tr>
<tr><td>Price</td><td>Minimum bid price at listing (typically $4.00)</td></tr>
<tr><td>Financial tests</td><td>Equity, market value, or earnings standards depending on the tier (Capital Market, Global Market, Global Select)</td></tr>
<tr><td>Governance</td><td>Independent board majority, audit committee, and NASDAQ corporate governance rules</td></tr>
</tbody>
</table>
<p>Uplistings from the OTC markets follow the same framework, with trading-history considerations. Requirements are tier-specific and change; the engagement begins with a requirements analysis against current NASDAQ rules.</p>
<h2>NYSE direct listing: the standards in brief</h2>
<table>
<thead><tr><th>Standard</th><th>What the NYSE looks at</th></tr></thead>
<tbody>
<tr><td>Market value</td><td>Aggregate market value of publicly held shares (for a primary direct floor listing, $100 million is the benchmark)</td></tr>
<tr><td>Distribution</td><td>400 round-lot shareholders; 1.1 million publicly held shares</td></tr>
<tr><td>Price</td><td>$4.00 minimum share price</td></tr>
<tr><td>Governance</td><td>NYSE Listed Company Manual governance standards</td></tr>
</tbody>
</table>
<h2>The cross-border dimension</h2>
<p>For an international issuer, the listing standards above are the visible half of the work. The invisible half is getting the company to the starting line: a holding structure the SEC and the exchange can accept, audited financials under acceptable standards, governance that satisfies the exchange's rules, and home-jurisdiction approvals completed in the right order. That structuring is the heart of <a href="/cross-border-practice/">the cross-border practice</a>.</p>
<h2>The engagement</h2>
<p>Mr. Altahawi's role is the listing advisor's role: readiness assessment, gap analysis against exchange standards, coordination of the disclosure document with U.S.-admitted securities counsel and auditors, the exchange application and dialogue with the exchange's listing qualifications staff, and the run-up to the first day of trading. Where new capital is part of the plan, the listing is paired with an issuer-driven <a href="/regulation-a-going-public/">Regulation A+ offering or S-1 registered offering</a>, self-directed by the issuer.</p>
<hr>
<p>Begin with a confidential readiness conversation: <a href="/contact/">contact the practice</a> or <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
"""
    return (head("direct-exchange-listings") + nav("direct-exchange-listings")
            + page_hero("Direct exchange listings on NASDAQ and NYSE", "Going public without an IPO.")
            + f'<div class="container"><div class="article full"><div class="prose">{prose}</div></div></div>'
            + FOOTER)


def rega_body():
    prose = f"""
<h2>Regulation A+ in one paragraph</h2>
<p>Regulation A+ (Title IV of the JOBS Act) lets a company offer securities to the general public, accredited and non-accredited investors alike, with an SEC-qualified offering circular (Form 1-A) instead of a full registration statement. Tier 2 allows up to $75 million in a rolling twelve-month period, preempts state blue-sky review, permits &ldquo;testing the waters&rdquo; before filing, and produces freely tradable securities. Paired with an exchange application, it is the &ldquo;mini-IPO&rdquo;: an issuer-driven public raise and a NASDAQ or NYSE listing in one coordinated process, with the raise itself conducted and self-directed by the issuer.</p>
<h2>Where each tool fits</h2>
<table>
<thead><tr><th>Tool</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Regulation A+ (Tier 2)</td><td>Public raises up to $75M from a broad investor base; consumer-facing brands with communities; listing vehicles</td></tr>
<tr><td>S-1 registration</td><td>Larger raises, institutional audiences, or a pure direct listing with no concurrent raise</td></tr>
<tr><td>Regulation D 506(b)/506(c)</td><td>Private placements to accredited investors: quiet, fast, no SEC qualification</td></tr>
<tr><td>Regulation S</td><td>Issuer-driven offshore offerings to non-U.S. investors alongside a domestic track</td></tr>
</tbody>
</table>
<h2>The Regulation A+ process</h2>
<ol>
<li><strong>Test the waters.</strong> Gauge investor interest publicly before committing to the filing.</li>
<li><strong>Prepare Form 1-A.</strong> The offering circular, with two years of audited financials for Tier 2.</li>
<li><strong>SEC qualification.</strong> Respond to staff comments through qualification of the issuer-driven offering.</li>
<li><strong>Raise and close.</strong> The issuer conducts its own offering, self-directed, through its own offering page or a broker-dealer the issuer engages. Neither Mr. Altahawi nor Adamson Brothers Corp. sells securities.</li>
<li><strong>List.</strong> Where the plan includes it, complete the exchange application so the securities trade on NASDAQ or NYSE from qualification.</li>
</ol>
<h2>The cross-border note</h2>
<p>Regulation A+ eligibility is limited to issuers organized in the United States or Canada. For an international company, that is a structuring question, not a closed door: where a raise under Regulation A+ is the right tool, the path usually runs through a properly built U.S. holding company, one of the core workstreams of <a href="/cross-border-practice/">the cross-border practice</a>, with Regulation S available for the offshore tranche alongside the domestic track.</p>
<h2>Candid limits</h2>
<p>Regulation A+ is not right for every company. Issuers organized outside the U.S. and Canada are not eligible; SEC-reporting companies generally are not either; and a raise without a distribution plan is a filing, not a financing. The first conversation in every engagement is whether this path fits, and the answer is sometimes no. That candor is the practice.</p>
<hr>
<p>Discuss an issuer-driven offering plan: <a href="/contact/">contact the practice</a> or <a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949 529 2500</a>.</p>
"""
    return (head("regulation-a-going-public") + nav("regulation-a-going-public")
            + page_hero("Regulation A+ and going public", "The JOBS Act &ldquo;mini-IPO&rdquo; and the issuer-driven offering toolkit, every raise self-directed by the issuer.")
            + f'<div class="container"><div class="article full"><div class="prose">{prose}</div></div></div>'
            + FOOTER)


def record_body():
    # VERBATIM per https://andyaltahawi.com/record/ — do not redraft.
    prose = """
<p class="lead">Andy Altahawi is an international attorney and capital markets consultant, and the founder and CEO of Adamson Brothers Corp. He served as Senior Vice President of Investment Banking at Prudential Securities (1994&ndash;1998) and founded Adamson Brothers Inc., a FINRA-registered broker-dealer from 1999 to 2007 (CRD&nbsp;#46684). His legal practice dates to 1988.</p>
<h2>Professional and Regulatory Record</h2>
<p>The professional and regulatory record of Andy Altahawi, including primary-source government records and his statement concerning the Longfin matter, is maintained on his official website.</p>
<p><a href="https://andyaltahawi.com/record/"><strong>View the record at andyaltahawi.com</strong></a></p>
<h2>Primary sources</h2>
<ul>
<li><a href="https://brokercheck.finra.org/firm/summary/46684" rel="noopener" target="_blank">FINRA BrokerCheck &mdash; Adamson Brothers Inc., CRD&nbsp;#46684</a></li>
<li><a href="/sec-comments/">Public comment letters to the U.S. Securities and Exchange Commission</a></li>
<li><a href="https://andyaltahawi.com/about/">Full professional biography</a></li>
</ul>
"""
    return (head("record") + nav("record")
            + page_hero("Record and Regulatory History",
                        fileline="Canonical publication: andyaltahawi.com/record")
            + f'<div class="container"><div class="article full short"><div class="prose">{prose}</div></div></div>'
            + FOOTER)


def longfin_body():
    # VERBATIM per https://andyaltahawi.com/record/longfin-statement/ — do not redraft.
    prose = """
<p class="lead">Mr. Altahawi&rsquo;s statement concerning the Longfin matter is published on his official website, alongside the primary-source documents.</p>
<p><a href="https://andyaltahawi.com/record/longfin-statement/"><strong>Read the statement at andyaltahawi.com</strong></a></p>
<p><a href="https://andyaltahawi.com/record/">Professional and regulatory record</a></p>
"""
    return (head("record/longfin-statement") + nav("record")
            + page_hero("The Longfin Matter: Statement",
                        fileline="Canonical publication: andyaltahawi.com/record/longfin-statement")
            + f'<div class="container"><div class="article full short"><div class="prose">{prose}</div></div></div>'
            + FOOTER)


LETTERS = [
    ("S7-2026-20", "The Trade-Through Rule and Locked and Crossed Markets Provisions of Regulation NMS",
     "The Commission is revisiting two pillars of Regulation NMS, the 2005 framework that governs how the U.S. national market system routes and prices orders: the trade-through rule (Rule 611), which requires trading centers to honor better-priced displayed quotations on other exchanges, and the provisions restricting locked and crossed markets. The review asks whether rules written for a slower, less consolidated market still serve investors in today's high-speed, multi-venue structure. Mr. Altahawi's comment letter is part of the public file for this rulemaking.",
     "https://www.sec.gov/comments/S7-2026-20/s7202620-996359-3131006.pdf"),
    ("4-913", "Roundtable on Preparations for 24-Hour Trading",
     "As exchanges and trading platforms move toward round-the-clock securities trading, the Commission convened a public roundtable on what a 24-hour market would demand of the national market system: market infrastructure and resilience, liquidity and price discovery outside traditional hours, investor protection, and the operational readiness of issuers, brokers, and clearing systems. Mr. Altahawi's submission is part of the public record for this roundtable.",
     "https://www.sec.gov/comments/4-913/4913-997699-3142926.pdf"),
    ("S7-2026-25", "Electronic Delivery of Information Under the Federal Securities Laws",
     "This rulemaking considers making electronic delivery the default for the information investors receive under the federal securities laws, prospectuses, reports, and shareholder communications, modernizing a paper-first framework that predates the internet, while addressing access and protections for investors who still rely on paper. Mr. Altahawi's comment letter is part of the public file for this rulemaking.",
     "https://www.sec.gov/comments/S7-2026-25/s7202625-997759-3143107.pdf"),
    ("S7-2026-27", "Regulation Crypto Assets",
     "Among the most debated questions in today's public discourse: how crypto assets should be regulated under the federal securities laws. This rulemaking takes up the framework for crypto asset offerings, trading, and custody: where the securities laws apply, how registration and disclosure should work for digital assets, and how investor protection is maintained as the market matures. Mr. Altahawi's comment letter is part of the public file for this rulemaking.",
     "https://www.sec.gov/comments/S7-2026-27/s7202627-1034939-3439347.pdf"),
]


def sec_comments_body():
    cards = "\n".join(f"""
<article class="letter">
  <span class="fn num">File No. {fn}</span>
  <h2>{title}</h2>
  <p>{para}</p>
  <a class="btn" href="{pdf}" target="_blank" rel="noopener">Read the comment letter (PDF)</a>
</article>""" for fn, title, para, pdf in LETTERS)
    intro = """<p>Rulemaking at the U.S. Securities and Exchange Commission is a public process: proposed rules and roundtables are opened for comment, and every letter received becomes part of the permanent public file. Andy Altahawi, an international attorney, member of the bar since 1988, with four decades across global law and the U.S. capital markets, participates in that process on regulations now under discussion in the public discourse. His comment letters are published below; each one is a hyperlink to the full letter as a PDF, so any reader can click through and read it in its entirety on sec.gov.</p>"""
    outro = f"""<p style="margin-top: var(--space-xl)">All letters are published by the SEC as received and remain permanently available on sec.gov. Questions about any of these submissions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>"""
    return (head("sec-comments") + nav("sec-comments")
            + page_hero("Public SEC comments on regulations in the public discourse",
                        fileline="Public comment letters, U.S. Securities and Exchange Commission")
            + f'<div class="container"><div class="article full"><div class="prose">{intro}</div><div class="letters">{cards}</div><div class="prose">{outro}</div></div></div>'
            + FOOTER)


def gallery_body():
    cards = []
    for f, focus, subject, desc in GALLERY:
        # the title carries the name; descriptions open with the place or moment
        if desc.startswith("Andy Altahawi "):
            desc = desc[len("Andy Altahawi "):]
            desc = desc[0].upper() + desc[1:]
        w, h = img_size(f"img/gallery/{f}")
        pos = f' style="object-position:{focus}"' if focus else ""
        cards.append(f"""
<figure class="g-card">
  <div class="frame"><img src="/img/gallery/{f}" alt="Andy Altahawi: {subject}" width="{w}" height="{h}" loading="lazy"{pos}></div>
  <figcaption><span class="g-title">Andy Altahawi: {subject}</span><span class="g-desc">{desc}</span></figcaption>
</figure>""")
    intro = """<p class="lead">Photos of Andy Altahawi, international attorney and cross-border counsel, at work in New York, at the exchanges, and across the practice's markets. Each photograph is captioned; for the full professional background, see <a href="/about/">the About page</a>.</p>"""
    return (head("gallery") + nav("gallery")
            + page_hero("Gallery")
            + f'<div class="container page-body">{intro}<div class="gallery-grid">{"".join(cards)}</div></div>'
            + FOOTER)


def sitemap_body():
    pages = [
        ("/", "Home", "The practice register, the co-counsel model, and the work."),
        ("/about/", "About Andy Altahawi", "Two professions, four decades: the full professional background."),
        ("/cross-border-practice/", "The cross-border practice", "Coordinated co-counsel across jurisdictions."),
        ("/direct-exchange-listings/", "Direct exchange listings", "NASDAQ and NYSE without an IPO, standards in brief."),
        ("/regulation-a-going-public/", "Regulation A+ and going public", "The mini-IPO and the issuer-driven offering toolkit."),
        ("/record/", "Record and regulatory history", "The published record, from the primary sources."),
        ("/record/longfin-statement/", "The Longfin matter, statement", "Mr. Altahawi's statement, on his official website."),
        ("/sec-comments/", "Public SEC comments", "Four comment letters in the SEC public file."),
        ("/gallery/", "Gallery", "Photographs of Andy Altahawi across the practice's markets."),
        ("/contact/", "Contact", "Confidential consultations and law firm co-counsel inquiries."),
        ("/sitemap/", "Sitemap", "This page."),
    ]
    items = "\n".join(f'<li><a href="{u}">{t}</a><p>{d}</p></li>' for u, t, d in pages)
    return (head("sitemap") + nav("sitemap")
            + page_hero("Sitemap", "Every page on andyaltahawiattorney.com, in one place.")
            + f'<div class="container page-body"><ul class="linklist">{items}</ul>'
            + f'<p style="margin-top: var(--space-xl)">Search engines read the machine-readable version at <a href="/sitemap.xml">/sitemap.xml</a>.</p></div>'
            + FOOTER)


def contact_body():
    main = f"""
<p class="lead">Consultations on cross-border matters, direct exchange listings, and issuer-driven Regulation A+ offerings are confidential and without obligation. Law firm co-counsel inquiries are welcome.</p>
<div class="contact-main">
  <a class="btn btn-primary" href="mailto:{EMAIL}">Email {EMAIL}</a>
  <a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949 529 2500</a>
  <p>Both channels reach Mr. Altahawi's office directly. This site sends nothing on your behalf and stores nothing you type.</p>
</div>
"""
    aside = """
<div class="wellbox"><h3>For companies</h3><p>A sentence or two about your company, its jurisdictions, whether financials are audited, and the objective: a U.S. listing, an issuer-driven cross-border offering, or a structuring question. That is enough for a first conversation.</p></div>
<div class="wellbox"><h3>For law firms</h3><p>Co-counsel inquiries are welcome: describe the matter's jurisdictions and posture, and where the cross-border or U.S. capital markets piece sits. Conflicts are checked before any substance is discussed.</p></div>
"""
    return (head("contact") + nav("contact")
            + page_hero("Contact", "Confidential and without obligation.")
            + f'<div class="container page-body"><div class="contact-grid"><div>{main}</div><aside>{aside}</aside></div></div>'
            + FOOTER)


def notfound_body():
    return (head("404") + nav(None)
            + page_hero("Page not found", 'The address may have changed. Every page is listed on <a href="/sitemap/">the sitemap</a>.')
            + FOOTER)


def sitemap_xml():
    urls = ["", "about/", "cross-border-practice/", "direct-exchange-listings/",
            "regulation-a-going-public/", "record/", "record/longfin-statement/",
            "sec-comments/", "gallery/", "sitemap/", "contact/"]
    entries = []
    for u in urls:
        extra = ""
        if u == "gallery/":
            extra = "".join(
                f"\n    <image:image><image:loc>{BASE}/img/gallery/{f}</image:loc>"
                f"<image:title>Andy Altahawi: {subject}</image:title></image:image>"
                for f, _, subject, _ in GALLERY)
        elif u == "about/":
            extra = (f"\n    <image:image><image:loc>{BASE}/img/profile.jpg</image:loc>"
                     "<image:title>Andy Altahawi at the NASDAQ MarketSite</image:title></image:image>")
        entries.append(f"  <url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod>{extra}\n  </url>")
    body = "\n".join(entries)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
            f"{body}\n</urlset>\n")


def main():
    global BELL_W, BELL_H, FLOOR_W, FLOOR_H, CELLP_W, CELLP_H
    BELL_W, BELL_H = img_size("img/gallery/andy-altahawi-nyse-opening-bell.jpg")
    FLOOR_W, FLOOR_H = img_size("img/gallery/andy-altahawi-trading-floor.jpg")
    CELLP_W, CELLP_H = img_size("img/gallery/andy-altahawi-nyse-office.jpg")

    out = {
        "index.html": home_body(),
        "about/index.html": about_body(),
        "cross-border-practice/index.html": practice_body(),
        "direct-exchange-listings/index.html": listings_body(),
        "regulation-a-going-public/index.html": rega_body(),
        "record/index.html": record_body(),
        "record/longfin-statement/index.html": longfin_body(),
        "sec-comments/index.html": sec_comments_body(),
        "gallery/index.html": gallery_body(),
        "sitemap/index.html": sitemap_body(),
        "contact/index.html": contact_body(),
        "404.html": notfound_body(),
        "sitemap.xml": sitemap_xml(),
        "robots.txt": f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n",
    }
    for rel, html in out.items():
        if rel.endswith(".html"):
            # typographic apostrophes in prose (attributes carry no apostrophes)
            head_part, body_part = html.split("</head>", 1)
            html = head_part + "</head>" + re.sub(r"(\w)'(\w)", "\u2019".join(("\\1", "\\2")), body_part)
        p = SITE / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html, encoding="utf-8")
    # self-check: no em/en dashes outside the verbatim record pages, no middle dots
    for rel, html in out.items():
        if rel in ("record/index.html", "record/longfin-statement/index.html") or not rel.endswith(("html",)):
            continue
        body = html.split("</head>", 1)[1]
        assert "\u2014" not in body and "&mdash;" not in body, f"em dash in {rel}"
        assert "\u00b7" not in body and "&middot;" not in body, f"middle dot in {rel}"
    print(f"built {len(out)} files, keywords: {KW.count(',') + 1} terms")


if __name__ == "__main__":
    main()
