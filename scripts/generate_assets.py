#!/usr/bin/env python3
"""Generates all static dark & light SVG assets for enclaireee's GitHub profile README.

Run:
    python3 scripts/generate_assets.py
"""
from html import escape
import os

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")

THEMES = {
    "dark": {
        "bg_a": "#0f141c",
        "bg_b": "#161c26",
        "border": "#262e3b",
        "div": "#232b38",
        "ink": "#f3eee6",
        "sub": "#b6afa4",
        "muted": "#8c857c",
        "accent": "#d4b48c",
        "pill_bg": "#1a212d",
        "pill_border": "#2d3748",
        "pill_ink": "#b8b1a6",
        "sun_a": "#f4eadb",
        "sun_b": "#c4b49c",
        "halo": "#eadcc6",
        "halo_op": "0.14",
        "contour": "#c3cede",
        "contour_op": "0.095",
        "ridge": [
            ("#2b3443", "#56667c", "0.55"),
            ("#212835", "#445266", "0.50"),
            ("#181e28", "#384456", "0.45"),
            ("#11161e", "#2b3544", "0.40"),
        ],
        "shadow_col": "#000000",
        "shadow_op": "0.34",
        "grain_op": "0.028",
        "motif": "#c8d2e0",
        "motif_op": "0.08",
        "motif_accent_op": "0.18",
        "lang": {
            "TypeScript": "#8ca4bd",
            "Swift": "#d49a76",
            "Python": "#8fa691",
            "C++": "#b39198",
            "GDScript": "#8294a8",
            "Other": "#757e8a",
        },
    },
    "light": {
        "bg_a": "#faf8f4",
        "bg_b": "#f0ebe2",
        "border": "#dfd7ca",
        "div": "#e3dcd0",
        "ink": "#1c1916",
        "sub": "#524a41",
        "muted": "#6e655a",
        "accent": "#b8845c",
        "pill_bg": "#efeae0",
        "pill_border": "#d9d0c2",
        "pill_ink": "#564e44",
        "sun_a": "#da9c72",
        "sun_b": "#eccfb7",
        "halo": "#d99b72",
        "halo_op": "0.15",
        "contour": "#6e6357",
        "contour_op": "0.11",
        "ridge": [
            ("#e6dfd5", "#f6f2ec", "0.55"),
            ("#d7cfc2", "#ece6dc", "0.50"),
            ("#c2b8a8", "#dbd3c7", "0.45"),
            ("#a39787", "#c4b9ab", "0.40"),
        ],
        "shadow_col": "#3a3128",
        "shadow_op": "0.07",
        "grain_op": "0.020",
        "motif": "#5a5046",
        "motif_op": "0.075",
        "motif_accent_op": "0.20",
        "lang": {
            "TypeScript": "#4f667a",
            "Swift": "#c07f5b",
            "Python": "#5b735d",
            "C++": "#8c6d73",
            "GDScript": "#667380",
            "Other": "#7c756c",
        },
    },
}

FONT_STYLE = """
      .display { font-family: Baskerville, "Iowan Old Style", "Palatino Linotype", Georgia, serif; }
      .sans { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif; }
      .mono { font-family: "SF Mono", ui-monospace, Menlo, Consolas, monospace; }
"""


def make_hero(theme: str) -> str:
    t = THEMES[theme]
    W, H = 900, 248
    r = t["ridge"]
    ticks = []
    for i in range(7):
        x = 768 + i * 16
        h = 7 if i % 3 == 0 else 4
        ticks.append(
            f'<line x1="{x}" y1="22" x2="{x}" y2="{22 + h}" stroke="{t["contour"]}" stroke-width="0.9" opacity="0.22"/>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">
  <defs>
    <clipPath id="hero-clip-{theme}">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14"/>
    </clipPath>
    <linearGradient id="hero-sky-{theme}" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg_a']}"/>
      <stop offset="100%" stop-color="{t['bg_b']}"/>
    </linearGradient>
    <linearGradient id="hero-sun-{theme}" x1="714" y1="50" x2="770" y2="106" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['sun_a']}"/>
      <stop offset="100%" stop-color="{t['sun_b']}"/>
    </linearGradient>
    <radialGradient id="hero-halo-{theme}" cx="742" cy="78" r="108" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['halo']}" stop-opacity="{t['halo_op']}"/>
      <stop offset="100%" stop-color="{t['halo']}" stop-opacity="0"/>
    </radialGradient>
    <filter id="hero-shadow-{theme}" x="-10%" y="-20%" width="120%" height="150%">
      <feDropShadow dx="0" dy="-4" stdDeviation="7" flood-color="{t['shadow_col']}" flood-opacity="{t['shadow_op']}"/>
    </filter>
    <filter id="hero-grain-{theme}" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" seed="4" result="noise"/>
      <feColorMatrix type="saturate" values="0" in="noise" result="mono"/>
      <feComponentTransfer in="mono">
        <feFuncA type="linear" slope="{t['grain_op']}"/>
      </feComponentTransfer>
    </filter>
    <style>{FONT_STYLE}</style>
  </defs>

  <g clip-path="url(#hero-clip-{theme})">
    <rect width="{W}" height="{H}" fill="url(#hero-sky-{theme})"/>

    <!-- Whisper-quiet topographic contour arcs & drafting ticks -->
    <path d="M 552 -16 C 586 86, 686 128, 914 80" stroke="{t['contour']}" stroke-width="0.9" opacity="{t['contour_op']}"/>
    <path d="M 634 -16 C 672 64, 758 98, 914 54" stroke="{t['contour']}" stroke-width="0.75" opacity="{t['contour_op']}"/>
    <path d="M 484 -16 C 524 102, 646 156, 914 106" stroke="{t['contour']}" stroke-width="0.6" opacity="0.055"/>
    {"".join(ticks)}

    <!-- Warm halo + sun / moon disc -->
    <circle cx="742" cy="78" r="108" fill="url(#hero-halo-{theme})"/>
    <circle cx="742" cy="78" r="28" fill="url(#hero-sun-{theme})"/>

    <!-- Sculptural layered paper ridges -->
    <g filter="url(#hero-shadow-{theme})">
      <path d="M 365 248 C 445 212, 518 168, 588 143 C 655 119, 712 150, 778 116 C 826 91, 866 96, 900 108 L 900 248 Z" fill="{r[0][0]}"/>
      <path d="M 365 248 C 445 212, 518 168, 588 143 C 655 119, 712 150, 778 116 C 826 91, 866 96, 900 108" stroke="{r[0][1]}" stroke-width="1" opacity="{r[0][2]}"/>
    </g>
    <g filter="url(#hero-shadow-{theme})">
      <path d="M 285 248 C 385 228, 472 204, 562 159 C 636 122, 696 101, 756 132 C 813 162, 856 140, 900 128 L 900 248 Z" fill="{r[1][0]}"/>
      <path d="M 285 248 C 385 228, 472 204, 562 159 C 636 122, 696 101, 756 132 C 813 162, 856 140, 900 128" stroke="{r[1][1]}" stroke-width="1" opacity="{r[1][2]}"/>
    </g>
    <g filter="url(#hero-shadow-{theme})">
      <path d="M 424 248 C 514 224, 588 176, 670 164 C 744 154, 802 190, 856 168 C 876 160, 889 156, 900 155 L 900 248 Z" fill="{r[2][0]}"/>
      <path d="M 424 248 C 514 224, 588 176, 670 164 C 744 154, 802 190, 856 168 C 876 160, 889 156, 900 155" stroke="{r[2][1]}" stroke-width="1" opacity="{r[2][2]}"/>
    </g>
    <g filter="url(#hero-shadow-{theme})">
      <path d="M 515 248 C 604 232, 688 208, 770 198 C 826 191, 868 196, 900 202 L 900 248 Z" fill="{r[3][0]}"/>
      <path d="M 515 248 C 604 232, 688 208, 770 198 C 826 191, 868 196, 900 202" stroke="{r[3][1]}" stroke-width="1" opacity="{r[3][2]}"/>
    </g>

    <!-- Ultra-subtle archival paper grain -->
    <rect width="{W}" height="{H}" filter="url(#hero-grain-{theme})"/>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" stroke="{t['border']}" stroke-width="1"/>

  <text x="56" y="106" class="display" font-size="38" font-weight="400" fill="{t['ink']}" letter-spacing="-0.015em">Muhammad Fatih Zamzami</text>
  <line x1="58" y1="128" x2="100" y2="128" stroke="{t['accent']}" stroke-width="1.6" stroke-linecap="round"/>
  <text x="57" y="153" class="sans" font-size="13.5" font-weight="400" fill="{t['sub']}" letter-spacing="0.02em">Electrical Engineering  ·  Control Systems, Web &amp; macOS</text>

  <circle cx="61" cy="204" r="2.6" fill="{t['accent']}"/>
  <text x="72" y="207.5" class="sans" font-size="11.5" font-weight="400" fill="{t['muted']}" letter-spacing="0.02em">Universitas Indonesia  ·  Depok, Indonesia</text>
</svg>
"""


def make_link_pill(theme: str, key: str, width: int, icon_svg: str, label: str, label_w: float, value: str, arrow: bool = True) -> str:
    t = THEMES[theme]
    H = 32
    label_x = 34
    dot_x = label_x + label_w + 8
    val_x = dot_x + 9
    arrow_el = (
        f'<path d="M {width - 17} 13 L {width - 12} 13 L {width - 12} 18 M {width - 12.2} 13.2 L {width - 17.5} 18.5" '
        f'stroke="{t["muted"]}" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>'
        if arrow
        else ""
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{H}" viewBox="0 0 {width} {H}" fill="none">
  <defs>
    <linearGradient id="pill-{key}-{theme}" x1="0" y1="0" x2="{width}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg_a']}"/>
      <stop offset="100%" stop-color="{t['bg_b']}"/>
    </linearGradient>
    <style>{FONT_STYLE}</style>
  </defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{H - 1}" rx="8" fill="url(#pill-{key}-{theme})" stroke="{t['border']}" stroke-width="1"/>
  {icon_svg}
  <text x="{label_x}" y="20" class="sans" font-size="11.5" font-weight="500" fill="{t['muted']}">{escape(label)}</text>
  <circle cx="{dot_x:.1f}" cy="16" r="1.4" fill="{t['accent']}"/>
  <text x="{val_x:.1f}" y="20" class="sans" font-size="11.5" font-weight="500" fill="{t['ink']}">{escape(value)}</text>
  {arrow_el}
</svg>
"""


def make_all_links(theme: str) -> dict[str, str]:
    t = THEMES[theme]
    acc = t["accent"]
    # Globe / compass icon (14x14 centered at x=19, y=16)
    portfolio_icon = (
        f'<circle cx="19" cy="16" r="5.5" stroke="{acc}" stroke-width="1.25"/>'
        f'<ellipse cx="19" cy="16" rx="2.5" ry="5.5" stroke="{acc}" stroke-width="1.05"/>'
        f'<line x1="13.8" y1="16" x2="24.2" y2="16" stroke="{acc}" stroke-width="1.05"/>'
    )
    # LinkedIn mark (minimal drawn vector)
    linkedin_icon = (
        f'<rect x="13.5" y="10.5" width="11" height="11" rx="2.2" stroke="{acc}" stroke-width="1.2"/>'
        f'<circle cx="16.5" cy="13.6" r="0.85" fill="{acc}"/>'
        f'<line x1="16.5" y1="15.6" x2="16.5" y2="19.1" stroke="{acc}" stroke-width="1.25" stroke-linecap="round"/>'
        f'<path d="M 19 19.1 L 19 16.5 C 19 15.6 21.5 15.6 21.5 16.7 L 21.5 19.1" stroke="{acc}" stroke-width="1.25" stroke-linecap="round"/>'
    )
    # Mail envelope icon
    email_icon = (
        f'<rect x="13.2" y="11.8" width="11.6" height="8.4" rx="1.6" stroke="{acc}" stroke-width="1.2"/>'
        f'<path d="M 13.8 12.6 L 19 16.5 L 24.2 12.6" stroke="{acc}" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return {
        f"link-portfolio-{theme}.svg": make_link_pill(theme, "portfolio", 166, portfolio_icon, "Portfolio", 47.0, "meweb", arrow=True),
        f"link-linkedin-{theme}.svg": make_link_pill(theme, "linkedin", 202, linkedin_icon, "LinkedIn", 46.5, "fatihzamzami", arrow=True),
        f"link-email-{theme}.svg": make_link_pill(theme, "email", 254, email_icon, "Email", 30.0, "muhfatihzamzami@gmail.com", arrow=False),
    }


PROJECTS = [
    {
        "slug": "scalar",
        "title": "Scalar",
        "tag": "macOS · Math",
        "desc1": "Instant, offline symbolic math & engineering",
        "desc2": "workbench for macOS on Apple silicon.",
        "lang": "Swift",
        "meta": ["Swift", "Apple Silicon", "MIT"],
        "motif": "scalar",
    },
    {
        "slug": "proof",
        "title": "Proof",
        "tag": "macOS · Studio",
        "desc1": "Native, offline-first macOS studio for LaTeX,",
        "desc2": "Mermaid diagrams, and Markdown with SyncTeX.",
        "lang": "Swift",
        "meta": ["Swift", "PDFKit", "LaTeX"],
        "motif": "proof",
    },
    {
        "slug": "arduino",
        "title": "arduino-sim",
        "tag": "Embedded · CLI",
        "desc1": "Run Arduino & ESP32 .ino sketches locally with",
        "desc2": "virtual clock, pins, and serial monitor.",
        "lang": "C++",
        "meta": ["C++17", "Python", "MIT"],
        "motif": "arduino",
    },
    {
        "slug": "ballplate",
        "title": "caslab-ballplate",
        "tag": "Control · Vision",
        "desc1": "2-DOF ball-and-plate PID controller with camera",
        "desc2": "vision tracking, logging, and telemetry UI.",
        "lang": "TypeScript",
        "meta": ["TypeScript", "Python", "ESP32"],
        "motif": "ballplate",
    },
    {
        "slug": "zabbix",
        "title": "mock_zabbix",
        "tag": "OT · SCADA",
        "desc1": "Self-contained Zabbix 7.0 OT observability lab",
        "desc2": "simulating gas transmission SCADA telemetry.",
        "lang": "Python",
        "meta": ["Python", "Zabbix", "Docker"],
        "motif": "zabbix",
    },
    {
        "slug": "aksarakala",
        "title": "AksaraKala",
        "tag": "Game · Godot 4",
        "desc1": "2D pixel-art action RPG rooted in Javanese &",
        "desc2": "Sundanese folklore, built in Godot 4.",
        "lang": "GDScript",
        "meta": ["GDScript", "Godot 4", "2D RPG"],
        "motif": "aksarakala",
    },
]


def project_motif_svg(motif: str, t: dict) -> str:
    m = t["motif"]
    op = t["motif_op"]
    acc = t["accent"]
    aop = t["motif_accent_op"]
    if motif == "scalar":
        return f"""
      <g opacity="{op}" stroke="{m}" stroke-width="1">
        <line x1="330" y1="126" x2="424" y2="126"/>
        <line x1="348" y1="68" x2="348" y2="136"/>
        <line x1="378" y1="74" x2="378" y2="126" stroke-dasharray="2 3"/>
        <line x1="408" y1="74" x2="408" y2="126" stroke-dasharray="2 3"/>
      </g>
      <path d="M 332 122 C 350 120, 362 84, 382 88 C 398 91, 408 72, 424 68" stroke="{acc}" stroke-width="1.35" opacity="{aop}"/>
      <circle cx="382" cy="88" r="2.6" fill="{acc}" opacity="0.28"/>
"""
    if motif == "proof":
        return f"""
      <g opacity="{op}" stroke="{m}" stroke-width="1">
        <rect x="348" y="70" width="52" height="66" rx="4"/>
        <rect x="360" y="78" width="52" height="66" rx="4"/>
        <line x1="370" y1="94" x2="402" y2="94"/>
        <line x1="370" y1="104" x2="398" y2="104"/>
        <line x1="370" y1="114" x2="392" y2="114"/>
      </g>
      <line x1="370" y1="87" x2="386" y2="87" stroke="{acc}" stroke-width="1.5" opacity="{aop}" stroke-linecap="round"/>
"""
    if motif == "arduino":
        return f"""
      <g opacity="{op}" stroke="{m}" stroke-width="1">
        <path d="M 326 118 H 346 V 96 H 366 V 118 H 386 V 96 H 406 V 118 H 426"/>
      </g>
      <path d="M 326 88 H 356 V 72 H 378 V 88 H 424" stroke="{acc}" stroke-width="1.3" opacity="{aop}"/>
      <circle cx="356" cy="72" r="2.2" fill="{acc}" opacity="0.26"/>
"""
    if motif == "ballplate":
        return f"""
      <g opacity="{op}" stroke="{m}" stroke-width="1">
        <line x1="326" y1="94" x2="424" y2="94" stroke-dasharray="3 3"/>
        <circle cx="394" cy="94" r="18"/>
        <circle cx="394" cy="94" r="9"/>
      </g>
      <path d="M 326 124 C 338 72, 352 72, 364 102 C 374 114, 384 86, 396 95 C 406 98, 414 93, 424 94" stroke="{acc}" stroke-width="1.35" opacity="{aop}"/>
      <circle cx="394" cy="94" r="2.6" fill="{acc}" opacity="0.30"/>
"""
    if motif == "zabbix":
        return f"""
      <g opacity="{op}" stroke="{m}" stroke-width="1">
        <line x1="342" y1="114" x2="374" y2="86"/>
        <line x1="374" y1="86" x2="408" y2="104"/>
        <line x1="342" y1="114" x2="388" y2="122"/>
        <line x1="388" y1="122" x2="408" y2="104"/>
        <circle cx="342" cy="114" r="3.5"/>
        <circle cx="388" cy="122" r="3.5"/>
        <circle cx="408" cy="104" r="3.5"/>
      </g>
      <circle cx="374" cy="86" r="4.2" stroke="{acc}" stroke-width="1.4" opacity="{aop}"/>
      <circle cx="374" cy="86" r="10" stroke="{acc}" stroke-width="0.9" opacity="0.11"/>
"""
    # aksarakala
    return f"""
      <path d="M 326 146 C 352 124, 376 106, 400 116 C 414 122, 428 110, 442 104 L 442 146 Z" fill="{m}" opacity="0.06"/>
      <path d="M 326 146 C 352 124, 376 106, 400 116 C 414 122, 428 110, 442 104" stroke="{m}" stroke-width="1" opacity="{op}"/>
      <circle cx="396" cy="84" r="11" stroke="{acc}" stroke-width="1.25" opacity="{aop}"/>
"""


def make_project_card(theme: str, proj: dict) -> str:
    t = THEMES[theme]
    W, CARD_H, H = 442, 148, 156
    slug = proj["slug"]
    lang_col = t["lang"].get(proj["lang"], t["lang"]["Other"])
    tag_text = proj["tag"]
    tag_w = max(72, int(len(tag_text) * 6.3 + 22))
    tag_x = W - 26 - tag_w - 18

    meta_text = "  ·  ".join(proj["meta"])
    motif = project_motif_svg(proj["motif"], t)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">
  <defs>
    <clipPath id="card-{slug}-{theme}">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{CARD_H - 1}" rx="12"/>
    </clipPath>
    <linearGradient id="cbg-{slug}-{theme}" x1="0" y1="0" x2="{W}" y2="{CARD_H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg_a']}"/>
      <stop offset="100%" stop-color="{t['bg_b']}"/>
    </linearGradient>
    <filter id="cgrain-{slug}-{theme}" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="2" seed="11" result="noise"/>
      <feColorMatrix type="saturate" values="0" in="noise" result="mono"/>
      <feComponentTransfer in="mono">
        <feFuncA type="linear" slope="{t['grain_op']}"/>
      </feComponentTransfer>
    </filter>
    <style>{FONT_STYLE}</style>
  </defs>

  <g clip-path="url(#card-{slug}-{theme})">
    <rect width="{W}" height="{CARD_H}" fill="url(#cbg-{slug}-{theme})"/>
    {motif}
    <rect width="{W}" height="{CARD_H}" filter="url(#cgrain-{slug}-{theme})"/>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{CARD_H - 1}" rx="12" stroke="{t['border']}" stroke-width="1"/>

  <!-- Title + domain pill + arrow -->
  <text x="26" y="38" class="display" font-size="21" font-weight="400" fill="{t['ink']}" letter-spacing="-0.01em">{escape(proj['title'])}</text>

  <rect x="{tag_x}" y="20" width="{tag_w}" height="21" rx="6" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="0.9"/>
  <text x="{tag_x + tag_w / 2:.1f}" y="34" text-anchor="middle" class="sans" font-size="10.2" font-weight="500" fill="{t['pill_ink']}" letter-spacing="0.02em">{escape(tag_text)}</text>

  <path d="M {W - 31} 27.5 L {W - 25} 27.5 L {W - 25} 33.5 M {W - 25.3} 27.8 L {W - 32} 34.5" stroke="{t['muted']}" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Subtle sand-gold rule -->
  <line x1="26" y1="51" x2="50" y2="51" stroke="{t['accent']}" stroke-width="1.35" stroke-linecap="round"/>

  <!-- Description -->
  <text x="26" y="74" class="sans" font-size="12.5" font-weight="400" fill="{t['sub']}">{escape(proj['desc1'])}</text>
  <text x="26" y="92.5" class="sans" font-size="12.5" font-weight="400" fill="{t['sub']}">{escape(proj['desc2'])}</text>

  <!-- Footer divider + language metadata -->
  <line x1="26" y1="112" x2="{W - 26}" y2="112" stroke="{t['div']}" stroke-width="0.9"/>
  <circle cx="30" cy="128" r="3.4" fill="{lang_col}"/>
  <text x="41" y="131.5" class="sans" font-size="11.2" font-weight="500" fill="{t['muted']}" letter-spacing="0.015em">{escape(meta_text)}</text>
</svg>
"""


EXPERIENCE_ROWS = [
    (
        "B.Eng. Electrical Engineering",
        "Universitas Indonesia",
        "Depok, ID · 2024 – present",
        "Focus on control systems, instrumentation, and software engineering.",
        True,
    ),
    (
        "Teaching Assistant",
        "Faculty of Engineering, UI (FTUI)",
        "Academic",
        "Advanced Mathematics 2 · previously Computational Thinking (2 terms).",
        True,
    ),
    (
        "SCADA & Automation Intern",
        "PT PGAS Telekomunikasi Nusantara",
        "Industrial OT",
        "Telemetry & alarm automation across Wonderware, Reliance, and Zabbix.",
        False,
    ),
    (
        "Software Engineer",
        "EXERCISE FTUI",
        "Engineering Org",
        "Full-stack client platforms built with Next.js, React, and Node.js.",
        False,
    ),
]


def make_experience_card(theme: str) -> str:
    t = THEMES[theme]
    W, H = 900, 268
    row_h = 62
    top_y = 24
    rows_svg = []

    # Spine line connecting timeline nodes
    first_cy = top_y + 18
    last_cy = top_y + (len(EXPERIENCE_ROWS) - 1) * row_h + 18
    rows_svg.append(
        f'<line x1="42" y1="{first_cy}" x2="42" y2="{last_cy}" stroke="{t["div"]}" stroke-width="1.2"/>'
    )

    for idx, (role, org, badge, notes, active) in enumerate(EXPERIENCE_ROWS):
        y = top_y + idx * row_h
        cy = y + 18
        if idx > 0:
            rows_svg.append(
                f'<line x1="66" y1="{y - 5}" x2="{W - 44}" y2="{y - 5}" stroke="{t["div"]}" stroke-width="0.9"/>'
            )
        # Consistent refined architectural node
        rows_svg.append(f'<circle cx="42" cy="{cy}" r="3.6" fill="{t["accent"]}"/>')
        rows_svg.append(f'<circle cx="42" cy="{cy}" r="7.2" stroke="{t["accent"]}" stroke-width="0.9" opacity="0.24"/>')

        # Role + Org on top line
        rows_svg.append(
            f'<text x="66" y="{y + 22}" class="display" font-size="17" font-weight="400" fill="{t["ink"]}">{escape(role)}</text>'
        )
        rows_svg.append(
            f'<text x="{W - 44}" y="{y + 21}" text-anchor="end" class="sans" font-size="11.5" font-weight="500" fill="{t["accent"]}" letter-spacing="0.015em">{escape(org)}  ·  <tspan fill="{t["muted"]}" font-weight="400">{escape(badge)}</tspan></text>'
        )
        # Notes on second line
        rows_svg.append(
            f'<text x="66" y="{y + 42}" class="sans" font-size="12.2" font-weight="400" fill="{t["sub"]}">{escape(notes)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">
  <defs>
    <clipPath id="exp-clip-{theme}">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12"/>
    </clipPath>
    <linearGradient id="exp-bg-{theme}" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg_a']}"/>
      <stop offset="100%" stop-color="{t['bg_b']}"/>
    </linearGradient>
    <filter id="exp-grain-{theme}" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="2" seed="17" result="noise"/>
      <feColorMatrix type="saturate" values="0" in="noise" result="mono"/>
      <feComponentTransfer in="mono">
        <feFuncA type="linear" slope="{t['grain_op']}"/>
      </feComponentTransfer>
    </filter>
    <style>{FONT_STYLE}</style>
  </defs>

  <g clip-path="url(#exp-clip-{theme})">
    <rect width="{W}" height="{H}" fill="url(#exp-bg-{theme})"/>
    <path d="M 620 268 C 700 242, 780 250, 845 216 C 870 202, 888 206, 900 212 L 900 268 Z" fill="{t['ridge'][2][0]}" opacity="0.55"/>
    <rect width="{W}" height="{H}" filter="url(#exp-grain-{theme})"/>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" stroke="{t['border']}" stroke-width="1"/>
  {"".join(rows_svg)}
</svg>
"""


STACK_COLUMNS = [
    ("Languages", [("TypeScript", "TypeScript"), ("Python", "Python"), ("Swift", "Swift"), ("C++", "C++")]),
    ("Web & Product", [("Next.js", "TypeScript"), ("React", "TypeScript"), ("Tailwind CSS", "GDScript"), ("Node.js", "Python")]),
    ("Control & OT", [("ESP32 & Arduino", "C++"), ("PID & Vision", "Python"), ("Zabbix", "Swift"), ("Wonderware", "Other")]),
    ("Compute & Native", [("SwiftUI & PDFKit", "Swift"), ("PyTorch", "Swift"), ("Docker", "TypeScript"), ("Godot 4", "GDScript")]),
]


def make_stack_card(theme: str) -> str:
    t = THEMES[theme]
    W, H = 900, 174
    pad_x = 46
    col_w = (W - pad_x * 2) / len(STACK_COLUMNS)
    cols_svg = []

    for i, (heading, items) in enumerate(STACK_COLUMNS):
        x = pad_x + i * col_w
        if i > 0:
            cols_svg.append(
                f'<line x1="{x - 20:.1f}" y1="28" x2="{x - 20:.1f}" y2="{H - 26}" stroke="{t["div"]}" stroke-width="1"/>'
            )
        cols_svg.append(
            f'<text x="{x:.1f}" y="42" class="display" font-size="16" font-weight="400" fill="{t["ink"]}">{escape(heading)}</text>'
        )
        cols_svg.append(
            f'<line x1="{x:.1f}" y1="53" x2="{x + 26:.1f}" y2="53" stroke="{t["accent"]}" stroke-width="1.35" stroke-linecap="round"/>'
        )
        for j, (item, color_key) in enumerate(items):
            iy = 78 + j * 23
            dot_col = t["lang"].get(color_key, t["accent"])
            cols_svg.append(f'<circle cx="{x + 3.5:.1f}" cy="{iy - 3.5:.1f}" r="2.6" fill="{dot_col}"/>')
            cols_svg.append(
                f'<text x="{x + 13:.1f}" y="{iy}" class="sans" font-size="12.2" font-weight="400" fill="{t["sub"]}">{escape(item)}</text>'
            )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">
  <defs>
    <clipPath id="stack-clip-{theme}">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12"/>
    </clipPath>
    <linearGradient id="stack-bg-{theme}" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg_a']}"/>
      <stop offset="100%" stop-color="{t['bg_b']}"/>
    </linearGradient>
    <filter id="stack-grain-{theme}" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="2" seed="23" result="noise"/>
      <feColorMatrix type="saturate" values="0" in="noise" result="mono"/>
      <feComponentTransfer in="mono">
        <feFuncA type="linear" slope="{t['grain_op']}"/>
      </feComponentTransfer>
    </filter>
    <style>{FONT_STYLE}</style>
  </defs>

  <g clip-path="url(#stack-clip-{theme})">
    <rect width="{W}" height="{H}" fill="url(#stack-bg-{theme})"/>
    <rect width="{W}" height="{H}" filter="url(#stack-grain-{theme})"/>
  </g>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" stroke="{t['border']}" stroke-width="1"/>
  {"".join(cols_svg)}
</svg>
"""


def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    written = []
    for theme in ("dark", "light"):
        files = {
            f"hero-{theme}.svg": make_hero(theme),
            f"experience-{theme}.svg": make_experience_card(theme),
            f"stack-{theme}.svg": make_stack_card(theme),
        }
        files.update(make_all_links(theme))
        for proj in PROJECTS:
            files[f"card-{proj['slug']}-{theme}.svg"] = make_project_card(theme, proj)

        for filename, content in files.items():
            path = os.path.join(ASSETS_DIR, filename)
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            written.append(filename)

    print(f"Generated {len(written)} SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
