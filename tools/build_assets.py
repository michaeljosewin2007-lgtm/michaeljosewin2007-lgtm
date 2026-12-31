"""Builds the animated SVG cards used by the profile README.

Run:  python tools/build_assets.py
Writes every file into assets/. Colours follow the portfolio theme.
GitHub shows SVGs through <img>, so everything is self-contained:
no scripts, no external fonts or images, CSS animations only.
"""
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG = "#0a0a0f"
CARD = "#0d0d14"
RED = "#ff3b3b"
ORANGE = "#ff8a4c"
PINK = "#ff006e"
AMBER = "#ffb800"
TEXT = "#e0e0e0"
MUTED = "#8892a0"
LINE = "#2a1518"

MONO = "'JetBrains Mono','Fira Code','Cascadia Code',Consolas,monospace"
SANS = "'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif"

BASE_CSS = f"""
.mono{{font-family:{MONO}}}
.sans{{font-family:{SANS}}}
.lbl{{font-family:{MONO};font-size:11px;letter-spacing:3px;fill:{RED};font-weight:700}}
.muted{{fill:{MUTED}}}
.dash{{stroke-dasharray:4 6;animation:flow 1.2s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-20}}}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes spinr{{to{{transform:rotate(-360deg)}}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes ring{{0%{{r:6;opacity:.9}}100%{{r:70;opacity:0}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""


def defs(w, h, extra=""):
    return f"""<defs>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0H0V28" fill="none" stroke="{RED}" stroke-opacity=".07"/>
  </pattern>
  <linearGradient id="fire" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{RED}"/><stop offset=".5" stop-color="{ORANGE}"/><stop offset="1" stop-color="#b91c1c"/>
  </linearGradient>
  <linearGradient id="fireh" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="0">
    <stop offset="0" stop-color="{RED}"/><stop offset=".6" stop-color="{ORANGE}"/><stop offset="1" stop-color="{AMBER}"/>
  </linearGradient>
  <linearGradient id="hot" x1="0" x2="1">
    <stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="{AMBER}"/>
  </linearGradient>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{RED}" stop-opacity=".35"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/>
  </radialGradient>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
  {extra}
</defs>"""


def frame(w, h, body, css="", label=None, corner=True):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
    lab = f'<text class="lbl" x="28" y="40">{escape(label)}</text>' if label else ""
    mark = ""
    if corner:  # small blinking terminal cursor, the profile's signature
        mark = f'<text class="mono" x="{w-46}" y="40" font-size="13" fill="{RED}">&gt;<tspan style="animation:blink 1s steps(1) infinite">_</tspan></text>'
    return f"""{head}
<style>{BASE_CSS}{css}</style>
{defs(w, h)}
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{CARD}" stroke="{RED}" stroke-opacity=".28"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#grid)"/>
{lab}{mark}
{body}
</svg>
"""


def save(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")
    print("wrote", name)


def text_w(s, size):
    return len(s) * size * 0.61


def pill(x, y, s, size=12, color=RED, fill="#140b0e"):
    w = text_w(s, size) + 22
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{size+14}" rx="{(size+14)/2:.0f}" fill="{fill}" stroke="{color}" stroke-opacity=".45"/>'
            f'<text class="mono" x="{x+11}" y="{y+size+3}" font-size="{size}" fill="{TEXT}">{escape(s)}</text>'), w


# ---------------------------------------------------------------- hero
def hero():
    w, h = 1000, 330
    roles = ["Self-updating AI agents in locked-down sandboxes.",
             "Local-first assistants with a 3D command center.",
             "Edge hardware that talks without the internet."]
    n = len(roles)
    per = 4
    total = per * n
    css = f"""
.role{{opacity:0;animation:roleCycle {total}s infinite}}
@keyframes roleCycle{{0%{{opacity:0;transform:translateY(10px)}}3%,{100/n-4:.1f}%{{opacity:1;transform:none}}{100/n-1:.1f}%,100%{{opacity:0;transform:translateY(-8px)}}}}
.type{{animation:type 2.2s steps(22) .3s both}}
@keyframes type{{from{{width:0}}to{{width:250px}}}}
.scan{{animation:scan 5s ease-in-out infinite}}
@keyframes scan{{0%{{transform:translateY(0);opacity:0}}10%{{opacity:.6}}90%{{opacity:.6}}100%{{transform:translateY({h-40}px);opacity:0}}}}
.r1{{transform-origin:800px 165px;animation:spin 18s linear infinite}}
.r2{{transform-origin:800px 165px;animation:spinr 26s linear infinite}}
.r3{{transform-origin:800px 165px;animation:spin 9s linear infinite}}
.core{{animation:pulse 2.4s ease-in-out infinite}}
.name{{animation:rise .9s ease-out both}}
"""
    role_txt = "".join(
        f'<text class="role sans" x="56" y="208" font-size="25" font-style="italic" fill="{TEXT}" style="animation-delay:{i*per}s">{escape(r)}</text>'
        for i, r in enumerate(roles))
    hexagon = lambda r: " ".join(f"{800 + r*__import__('math').cos(__import__('math').radians(60*k+30)):.1f},{165 + r*__import__('math').sin(__import__('math').radians(60*k+30)):.1f}" for k in range(6))
    body = f"""
<clipPath id="tp"><rect class="type" x="56" y="58" width="250" height="24"/></clipPath>
<text class="mono" x="56" y="76" font-size="15" fill="{MUTED}" clip-path="url(#tp)">~/michael $ <tspan fill="{RED}">whoami</tspan></text>
<text class="lbl" x="56" y="110" style="letter-spacing:5px">SOFTWARE · AI AGENTS · SECURE SYSTEMS</text>
<text class="name sans" x="54" y="170" font-size="58" font-weight="800" fill="url(#fire)">Michael Josewin A</text>
{role_txt}
<rect x="56" y="226" width="70" height="3" rx="1.5" fill="{RED}"/>
<text class="mono" x="56" y="268" font-size="12.5" letter-spacing="3" fill="{MUTED}">CHENNAI · B.E. CSE '29 · SATHYABAMA · CGPA 9.12</text>
<text class="mono" x="56" y="292" font-size="12.5" letter-spacing="3" fill="{MUTED}">4 INTERNSHIPS · <tspan fill="{ORANGE}">HACKATHON WINNER</tspan></text>

<circle cx="800" cy="165" r="150" fill="url(#glow)"/>
<g class="r1"><polygon points="{hexagon(118)}" fill="none" stroke="{RED}" stroke-opacity=".35" stroke-dasharray="6 10"/></g>
<g class="r2"><polygon points="{hexagon(92)}" fill="none" stroke="{ORANGE}" stroke-opacity=".55"/>
  <circle cx="892" cy="165" r="5" fill="{ORANGE}"/><circle cx="708" cy="165" r="3" fill="{AMBER}"/></g>
<g class="r3"><circle cx="800" cy="165" r="62" fill="none" stroke="url(#hot)" stroke-width="2" stroke-dasharray="40 160"/>
  <circle cx="862" cy="165" r="4" fill="{PINK}"/></g>
<g class="core"><polygon points="{hexagon(40)}" fill="#160a0c" stroke="{RED}" stroke-width="2"/></g>
<text class="sans" x="800" y="182" font-size="44" font-weight="800" fill="{TEXT}" text-anchor="middle">M</text>
<rect class="scan" x="20" y="20" width="{w-40}" height="2" fill="url(#fireh)" opacity="0"/>
"""
    save("hero.svg", frame(w, h, body, css, corner=False))


# ---------------------------------------------------------------- stats
def stats():
    w, h = 1000, 150
    items = [("9.12", "CGPA", "B.E. CSE, Sathyabama"),
             ("4", "INTERNSHIPS", "XR · full stack · data"),
             ("1st", "INTERNATIONAL", "LUT University hackathon"),
             ("1,600+", "AUTOMATED TESTS", "on the Genos agent alone")]
    cells = ""
    cw = w / 4
    for i, (big, lab, sub) in enumerate(items):
        cx = cw * i + cw / 2
        cells += f"""<g style="animation:rise .7s ease-out {0.15*i:.2f}s both">
<text class="sans" x="{cx}" y="70" font-size="42" font-weight="800" fill="url(#fire)" text-anchor="middle">{big}</text>
<text class="lbl" x="{cx}" y="98" text-anchor="middle">{lab}</text>
<text class="mono" x="{cx}" y="120" font-size="11.5" fill="{MUTED}" text-anchor="middle">{escape(sub)}</text></g>"""
        if i:
            cells += f'<line x1="{cw*i}" y1="34" x2="{cw*i}" y2="120" stroke="{RED}" stroke-opacity=".18"/>'
    save("stats.svg", frame(w, h, cells, corner=False))


# ---------------------------------------------------------------- project cards
CARD_W, CARD_H = 500, 270


def node(x, y, label, color=RED, r=24, delay=0):
    return (f'<g style="animation:pulse 2.6s ease-in-out {delay}s infinite">'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#140b0e" stroke="{color}" stroke-width="1.6"/></g>'
            f'<text class="mono" x="{x}" y="{y+4}" font-size="10.5" font-weight="700" fill="{TEXT}" text-anchor="middle">{label}</text>')


def card_genos_agent():
    css = """
.pkt{animation:pkt 4s ease-in-out infinite}
@keyframes pkt{0%{transform:translate(0,0);opacity:0}8%{opacity:1}45%{transform:translate(170px,0)}55%{transform:translate(170px,0)}92%{opacity:1;transform:translate(300px,0)}100%{transform:translate(300px,0);opacity:0}}
.lock{animation:pulse 2s ease-in-out infinite}
.ok{animation:okp 4s ease-in-out infinite}
@keyframes okp{0%,80%{opacity:.25}88%,100%{opacity:1}}
"""
    body = f"""
<path d="M110 92 L110 200 M110 92 L60 150 M110 92 L160 150" class="dash" stroke="{ORANGE}" stroke-opacity=".6" fill="none"/>
{node(110, 92, 'ORCH', ORANGE)}{node(60, 160, 'ENG', RED, 22, .4)}{node(160, 160, 'CRIT', RED, 22, .8)}
<rect x="225" y="98" width="130" height="108" rx="12" fill="#120a0c" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 4"/>
<text class="mono" x="290" y="122" font-size="10" fill="{MUTED}" text-anchor="middle">SANDBOX</text>
<g class="lock"><rect x="275" y="146" width="30" height="24" rx="4" fill="none" stroke="{RED}" stroke-width="2"/>
<path d="M281 146 v-8 a9 9 0 0 1 18 0 v8" fill="none" stroke="{RED}" stroke-width="2"/></g>
<text class="mono" x="290" y="192" font-size="9.5" fill="{MUTED}" text-anchor="middle">no network</text>
<line x1="185" y1="152" x2="440" y2="152" class="dash" stroke="{RED}" stroke-opacity=".5"/>
<g class="pkt"><rect x="160" y="144" width="26" height="16" rx="3" fill="{ORANGE}"/><text class="mono" x="173" y="156" font-size="9" text-anchor="middle" fill="{BG}">diff</text></g>
<g class="ok"><path d="M440 118 l30 10 v22 c0 18 -14 28 -30 34 c-16 -6 -30 -16 -30 -34 v-22 z" fill="#140b0e" stroke="{AMBER}" stroke-width="2"/>
<path d="M427 150 l9 9 l17 -18" fill="none" stroke="{AMBER}" stroke-width="3"/></g>
<text class="mono" x="440" y="206" font-size="9.5" fill="{MUTED}" text-anchor="middle">owner ok</text>
<text class="mono" x="28" y="246" font-size="11" fill="{MUTED}">agents propose · the sandbox proves · you decide</text>
"""
    save("card-genos-agent.svg", frame(CARD_W, CARD_H, body, css, "AI AGENTS · SANDBOX"))


def card_genos_room():
    css = """
.walker{animation:walk 9s ease-in-out infinite}
@keyframes walk{0%,8%{transform:translate(0,0)}30%,42%{transform:translate(120px,-18px)}64%,76%{transform:translate(236px,4px)}100%{transform:translate(0,0)}}
.s1{animation:lit 9s infinite}.s2{animation:lit 9s 3s infinite}.s3{animation:lit 9s 6s infinite}
@keyframes lit{0%,30%{fill-opacity:.12}8%,24%{fill-opacity:.9}}
.bar{animation:bars 1.4s ease-in-out infinite alternate}
@keyframes bars{from{transform:scaleY(.3)}to{transform:scaleY(1)}}
"""
    screens = ""
    for i, (x, y, t) in enumerate([(70, 78, "MAIL"), (196, 62, "CAL"), (322, 78, "NEWS")]):
        screens += (f'<rect class="s{i+1}" x="{x}" y="{y}" width="96" height="58" rx="6" fill="{ORANGE}" fill-opacity=".12" stroke="{ORANGE}" stroke-opacity=".7"/>'
                    f'<text class="mono" x="{x+48}" y="{y+34}" font-size="11" font-weight="700" fill="{TEXT}" text-anchor="middle">{t}</text>')
    bars = "".join(f'<rect class="bar" x="{404+i*7}" y="196" width="4" height="22" rx="2" fill="{RED}" style="transform-origin:{406+i*7}px 218px;animation-delay:{i*0.15:.2f}s"/>' for i in range(6))
    body = f"""
<path d="M40 230 L250 186 L460 230" fill="none" stroke="{RED}" stroke-opacity=".35"/>
<path d="M40 230 L40 70 M460 230 L460 70 M250 186 L250 40" stroke="{RED}" stroke-opacity=".15"/>
{screens}
<g class="walker"><circle cx="110" cy="190" r="9" fill="{RED}"/><rect x="104" y="200" width="12" height="18" rx="5" fill="{RED}" fill-opacity=".8"/>
<ellipse cx="110" cy="222" rx="14" ry="3" fill="{RED}" fill-opacity=".25"/></g>
{bars}
<text class="mono" x="404" y="236" font-size="9.5" fill="{MUTED}">voice</text>
<text class="mono" x="28" y="252" font-size="11" fill="{MUTED}">a private assistant that walks to your data</text>
"""
    save("card-genos-room.svg", frame(CARD_W, CARD_H, body, css, "LOCAL AI · 3D ROOM"))


def card_lora():
    css = f"""
.wave circle{{fill:none;stroke:{ORANGE};animation:ring 2.4s ease-out infinite}}
.road{{stroke-dasharray:18 14;animation:roadm 1s linear infinite}}
@keyframes roadm{{to{{stroke-dashoffset:-32}}}}
.alert{{animation:pulse 1.2s ease-in-out infinite}}
"""
    car = lambda x, y, c: (f'<rect x="{x}" y="{y}" width="64" height="26" rx="8" fill="#140b0e" stroke="{c}" stroke-width="1.8"/>'
                           f'<circle cx="{x+15}" cy="{y+28}" r="6" fill="{BG}" stroke="{c}"/><circle cx="{x+49}" cy="{y+28}" r="6" fill="{BG}" stroke="{c}"/>')
    body = f"""
<line class="road" x1="20" y1="214" x2="480" y2="214" stroke="{RED}" stroke-opacity=".35" stroke-width="2"/>
{car(70, 170, RED)}
<g class="wave"><circle cx="102" cy="158" r="6"/><circle cx="102" cy="158" r="6" style="animation-delay:.8s"/><circle cx="102" cy="158" r="6" style="animation-delay:1.6s"/></g>
<rect x="96" y="152" width="12" height="10" rx="2" fill="{ORANGE}"/>
{car(350, 170, AMBER)}
<g class="alert"><path d="M382 108 l20 34 h-40 z" fill="none" stroke="{AMBER}" stroke-width="2"/>
<text class="mono" x="382" y="137" font-size="15" font-weight="800" fill="{AMBER}" text-anchor="middle">!</text></g>
<rect x="196" y="70" width="118" height="46" rx="8" fill="#120a0c" stroke="{RED}" stroke-opacity=".6"/>
<text class="mono" x="255" y="90" font-size="9.5" fill="{MUTED}" text-anchor="middle">CAMERA</text>
<text class="mono" x="255" y="106" font-size="11" fill="{TEXT}" text-anchor="middle">risk ahead</text>
<line x1="255" y1="116" x2="255" y2="150" class="dash" stroke="{RED}" stroke-opacity=".5"/>
<text class="mono" x="28" y="252" font-size="11" fill="{MUTED}">vehicle to vehicle warnings · no internet needed</text>
"""
    save("card-lora.svg", frame(CARD_W, CARD_H, body, css, "IOT · EDGE VISION"))


def card_voca():
    css = """
.wv{animation:wv 1.1s ease-in-out infinite alternate}
@keyframes wv{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
.on{animation:pulse 2s ease-in-out infinite}
"""
    bars = "".join(f'<rect class="wv" x="{196+i*11}" y="{137-hh/2}" width="5" height="{hh}" rx="2.5" fill="{ORANGE}" style="transform-origin:{198+i*11}px 137px;animation-delay:{i*.13:.2f}s"/>'
                   for i, hh in enumerate([18, 34, 52, 30, 60, 40, 54, 26, 16]))
    body = f"""
<rect x="62" y="66" width="82" height="142" rx="14" fill="#120a0c" stroke="{RED}" stroke-width="1.6"/>
<circle class="on" cx="103" cy="128" r="24" fill="none" stroke="{AMBER}" stroke-width="3"/><circle cx="103" cy="128" r="13" fill="{RED}" fill-opacity=".7"/>
<text class="mono" x="103" y="182" font-size="9.5" fill="{TEXT}" text-anchor="middle">agent on</text>
<path d="M150 137 H 186 M300 137 H 336" class="dash" stroke="{RED}" stroke-opacity=".7" fill="none"/>
{bars}
<text class="mono" x="242" y="196" font-size="9.5" fill="{MUTED}" text-anchor="middle">bluetooth</text>
<rect x="340" y="92" width="112" height="76" rx="7" fill="#140b0e" stroke="{AMBER}" stroke-width="1.6"/>
<path d="M328 178 H 464 L 456 188 H 336 Z" fill="#140b0e" stroke="{AMBER}" stroke-width="1.6"/>
<text class="mono" x="396" y="126" font-size="11" fill="{TEXT}" text-anchor="middle">voice AI</text>
<text class="mono" x="396" y="145" font-size="9.5" fill="{MUTED}" text-anchor="middle">+ summary</text>
<text class="mono" x="28" y="246" font-size="11" fill="{MUTED}">picks up when you can't, and takes a message</text>
"""
    save("card-voca.svg", frame(CARD_W, CARD_H, body, css, "VOICE AI · ANDROID"))


def card_sentinel():
    css = """
.good{animation:good 4s ease-in-out infinite}
@keyframes good{0%{transform:translate(0,0);opacity:0}12%{opacity:1}85%{opacity:1}100%{transform:translate(316px,0);opacity:0}}
.bad{animation:bad 4s ease-in-out 1s infinite}
@keyframes bad{0%{transform:translate(0,0);opacity:0}12%{opacity:1}45%,80%{transform:translate(116px,0);opacity:1}100%{transform:translate(116px,0);opacity:0}}
.sh{animation:pulse 2.4s infinite}
"""
    body = f"""
<text class="mono" x="40" y="86" font-size="9.5" fill="{MUTED}">WEB · MAIL · PDF</text>
<line x1="40" y1="112" x2="460" y2="112" class="dash" stroke="{ORANGE}" stroke-opacity=".5"/>
<line x1="40" y1="172" x2="200" y2="172" class="dash" stroke="{RED}" stroke-opacity=".5"/>
<path d="M250 66 l52 17 v46 c0 36 -24 58 -52 70 c-28 -12 -52 -34 -52 -70 v-46 z" fill="#140b0e" stroke="{RED}" stroke-width="2.2"/>
<path class="sh" d="M250 80 l39 13 v36 c0 28 -18 45 -39 55 c-21 -10 -39 -27 -39 -55 v-36 z" fill="none" stroke="{AMBER}" stroke-width="1.4"/>
<text class="mono" x="250" y="140" font-size="11" font-weight="700" fill="{TEXT}" text-anchor="middle">CHECK</text>
<g class="good"><rect x="44" y="103" width="30" height="18" rx="4" fill="{AMBER}"/><text class="mono" x="59" y="116" font-size="10" font-weight="700" text-anchor="middle" fill="{BG}">ok</text></g>
<g class="bad"><rect x="44" y="163" width="30" height="18" rx="4" fill="{RED}"/><text class="mono" x="59" y="176" font-size="10" font-weight="700" text-anchor="middle" fill="{BG}">!!</text></g>
<rect x="368" y="142" width="92" height="50" rx="10" fill="#140b0e" stroke="{ORANGE}" stroke-width="1.6"/>
<text class="mono" x="414" y="164" font-size="11" fill="{TEXT}" text-anchor="middle">your AI</text>
<text class="mono" x="414" y="181" font-size="9.5" fill="{MUTED}" text-anchor="middle">+ tools</text>
<path d="M414 118 V 138" class="dash" stroke="{ORANGE}" stroke-opacity=".7"/>
<text class="mono" x="28" y="246" font-size="11" fill="{MUTED}">verify the input, control the actions</text>
"""
    save("card-sentinel.svg", frame(CARD_W, CARD_H, body, css, "LLM SECURITY · GATEWAY"))


def card_monitor():
    css = """
.sw{transform-origin:140px 138px;animation:spin 5s linear infinite}
.b1{animation:pulse 2.2s infinite}.b2{animation:pulse 2.2s .7s infinite}.b3{animation:pulse 2.2s 1.4s infinite}
"""
    rows = ""
    for i, (v, col) in enumerate([(94, RED), (71, ORANGE), (48, AMBER), (22, MUTED)]):
        y = 78 + i * 33
        rows += (f'<text class="mono" x="262" y="{y+12}" font-size="10.5" fill="{MUTED}">CVE</text>'
                 f'<rect x="294" y="{y+3}" width="130" height="9" rx="4.5" fill="#1c1216"/>'
                 f'<rect x="294" y="{y+3}" width="{v*1.3:.0f}" height="9" rx="4.5" fill="{col}"/>'
                 f'<text class="mono" x="436" y="{y+12}" font-size="10.5" fill="{TEXT}">{v}</text>')
    body = f"""
<circle cx="140" cy="138" r="70" fill="#120a0c" stroke="{RED}" stroke-width="1.6"/>
<ellipse cx="140" cy="138" rx="30" ry="70" fill="none" stroke="{RED}" stroke-opacity=".4"/>
<path d="M70 138 H 210 M80 104 H 200 M80 172 H 200" stroke="{RED}" stroke-opacity=".35" fill="none"/>
<path class="sw" d="M140 138 L 140 68 A 70 70 0 0 1 189 88 Z" fill="{ORANGE}" fill-opacity=".28"/>
<circle class="b1" cx="112" cy="112" r="5" fill="{AMBER}"/><circle class="b2" cx="168" cy="126" r="5" fill="{RED}"/><circle class="b3" cx="134" cy="178" r="5" fill="{ORANGE}"/>
{rows}
<text class="mono" x="28" y="246" font-size="11" fill="{MUTED}">what is being attacked, and what to fix first</text>
"""
    save("card-monitor.svg", frame(CARD_W, CARD_H, body, css, "THREAT INTELLIGENCE"))


def card_voidbound():
    css = """
.ship{animation:ship 7s ease-in-out infinite}
@keyframes ship{0%,100%{transform:translate(0,0)}50%{transform:translate(150px,-10px)}}
.fl{animation:pulse .5s infinite}.star{animation:pulse 3s infinite}
.boss{animation:pulse 1.8s infinite}
"""
    stars = "".join(f'<circle class="star" cx="{x}" cy="{y}" r="1.6" fill="{TEXT}" style="animation-delay:{i*.4:.1f}s"/>'
                    for i, (x, y) in enumerate([(60, 74), (140, 62), (210, 84), (300, 66), (360, 92), (94, 104), (270, 104)]))
    stops = "".join(f'<circle cx="{56+i*62}" cy="192" r="4.5" fill="{CARD}" stroke="{ORANGE}" stroke-width="1.8"/>' for i in range(6))
    body = f"""
{stars}
<line x1="40" y1="192" x2="450" y2="192" class="dash" stroke="{RED}" stroke-opacity=".5"/>{stops}
<g class="ship"><path d="M80 146 L 100 130 H 160 L 190 146 L 160 160 H 96 Z" fill="#140b0e" stroke="{RED}" stroke-width="2"/>
<path d="M150 134 L 174 145 H 146 Z" fill="{AMBER}" fill-opacity=".8"/>
<path class="fl" d="M80 146 L 56 139 V 153 Z" fill="{ORANGE}"/>
<circle cx="112" cy="146" r="3" fill="{AMBER}"/><circle cx="124" cy="146" r="3" fill="{AMBER}"/><circle cx="136" cy="146" r="3" fill="{AMBER}"/></g>
<g class="boss"><path d="M430 142 l16 26 l-16 26 l-16 -26 z" fill="#140b0e" stroke="{PINK}" stroke-width="2.2"/><circle cx="430" cy="168" r="5" fill="{PINK}"/></g>
<text class="mono" x="430" y="214" font-size="9.5" fill="{MUTED}" text-anchor="middle">boss</text>
<text class="mono" x="28" y="246" font-size="11" fill="{MUTED}">one more house, or back to the ship?</text>
"""
    save("card-voidbound.svg", frame(CARD_W, CARD_H, body, css, "CO-OP GAME · ROBLOX"))


def card_luxora():
    css = """
.cam{animation:cam 8s ease-in-out infinite}
@keyframes cam{0%,100%{transform:translate(0,0)}33%{transform:translate(118px,-6px)}66%{transform:translate(290px,0)}}
.w1{animation:pulse 3s infinite}.w2{animation:pulse 3s 1s infinite}.w3{animation:pulse 3s 2s infinite}
"""
    def tower(x, y, tw, th, name):
        wins = "".join(f'<rect class="w{(r+c)%3+1}" x="{x+12+c*18}" y="{y+12+r*18}" width="9" height="9" rx="1.5" fill="{AMBER}"/>'
                       for r in range((th-12)//18) for c in range((tw-14)//18))
        return (f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="4" fill="#140b0e" stroke="{ORANGE}" stroke-opacity=".8"/>{wins}'
                f'<text class="mono" x="{x+tw/2}" y="212" font-size="9.5" fill="{MUTED}" text-anchor="middle">{name}</text>')
    body = f"""
{tower(46, 142, 86, 52, 'coast')}{tower(160, 124, 68, 70, 'alpine')}{tower(268, 66, 68, 128, 'city')}{tower(372, 142, 86, 52, 'forest')}
<path d="M160 124 L194 98 L228 124" fill="none" stroke="{ORANGE}" stroke-opacity=".8"/>
<line x1="30" y1="194" x2="470" y2="194" stroke="{RED}" stroke-opacity=".4"/>
<g class="cam"><circle cx="86" cy="182" r="7" fill="{RED}"/><path d="M93 182 l18 -9 v18 z" fill="{RED}" fill-opacity=".45"/></g>
<text class="mono" x="28" y="246" font-size="11" fill="{MUTED}">four hotels you can walk through in the browser</text>
"""
    save("card-luxora.svg", frame(CARD_W, CARD_H, body, css, "REAL-TIME 3D · WEB"))


# ---------------------------------------------------------------- how it works (high level only)
def flow(name, label, steps, foot):
    w, h = 1000, 250
    n = len(steps)
    gap = 18
    bw = (w - 56 - gap * (n - 1)) / n
    css = "".join(f".st{i}{{animation:stp {n*0.9:.1f}s ease-in-out {i*0.9:.1f}s infinite}}" for i in range(n))
    css += f"@keyframes stp{{0%,{100/n:.0f}%{{stroke-opacity:1;filter:none}}{100/n+8:.0f}%,100%{{stroke-opacity:.3}}}}"
    body = ""
    for i, (title, sub) in enumerate(steps):
        x = 28 + i * (bw + gap)
        body += (f'<rect class="st{i}" x="{x:.1f}" y="70" width="{bw:.1f}" height="96" rx="12" fill="#120a0c" stroke="{RED}" stroke-width="1.6" stroke-opacity=".3"/>'
                 f'<text class="mono" x="{x+14:.1f}" y="94" font-size="10" fill="{RED}" font-weight="700">0{i+1}</text>'
                 f'<text class="sans" x="{x+bw/2:.1f}" y="124" font-size="15" font-weight="700" fill="{TEXT}" text-anchor="middle">{escape(title)}</text>'
                 f'<text class="mono" x="{x+bw/2:.1f}" y="146" font-size="10" fill="{MUTED}" text-anchor="middle">{escape(sub)}</text>')
        if i < n - 1:
            ax = x + bw
            body += f'<path d="M{ax+3:.1f} 118 h{gap-8}" class="dash" stroke="{ORANGE}" stroke-width="2"/><path d="M{ax+gap-6:.1f} 114 l5 4 l-5 4" fill="{ORANGE}"/>'
    body += f'<rect x="28" y="186" width="{w-56}" height="38" rx="10" fill="#0f0a0d" stroke="{RED}" stroke-opacity=".2"/>'
    body += f'<text class="mono" x="{w/2}" y="210" font-size="11.5" letter-spacing="3" fill="{MUTED}" text-anchor="middle">{escape(foot)}</text>'
    save(name, frame(w, h, body, css, label))


# ---------------------------------------------------------------- experience timeline
def experience():
    w, h = 1000, 260
    items = [("JUN – JUL 2026", "InGage Technologies", "XR | AR | VR | Metaverse Intern", RED),
             ("DEC 26 – JAN 27", "Cognifyz IT Solutions", "Full Stack Development Intern", ORANGE),
             ("DEC 26 – JAN 27", "InAmigos Foundation", "Full Stack Intern", AMBER),
             ("AUG – SEP 2025", "SoftServe Hub", "Data Analytics · Best Performer", PINK)]
    css = ".tl{stroke-dasharray:900;stroke-dashoffset:900;animation:draw 2.4s ease-out .2s forwards}@keyframes draw{to{stroke-dashoffset:0}}"
    body = f'<line class="tl" x1="60" y1="130" x2="940" y2="130" stroke="url(#fireh)" stroke-width="2"/>'
    for i, (d, co, role, c) in enumerate(items):
        x = 130 + i * 247
        dl = 0.4 + i * 0.35
        body += (f'<g style="animation:rise .6s ease-out {dl:.2f}s both">'
                 f'<circle cx="{x}" cy="130" r="9" fill="{CARD}" stroke="{c}" stroke-width="2.5"/><circle cx="{x}" cy="130" r="3.5" fill="{c}"/>'
                 f'<text class="mono" x="{x}" y="96" font-size="11" letter-spacing="2" fill="{c}" font-weight="700" text-anchor="middle">{d}</text>'
                 f'<text class="sans" x="{x}" y="172" font-size="16" font-weight="700" fill="{TEXT}" text-anchor="middle">{escape(co)}</text>'
                 f'<text class="mono" x="{x}" y="194" font-size="10.5" fill="{MUTED}" text-anchor="middle">{escape(role)}</text></g>')
    body += f'<circle cx="{130}" cy="130" r="16" fill="none" stroke="{RED}" style="animation:pulse 1.8s infinite"/>'
    body += f'<text class="mono" x="130" y="226" font-size="9.5" fill="{RED}" text-anchor="middle" letter-spacing="2">★ HIGHLIGHT</text>'
    save("experience.svg", frame(w, h, body, css, "EXPERIENCE · INTERNSHIPS"))


# ---------------------------------------------------------------- wins
def wins():
    w, h = 1000, 300
    top = [("2026", "Digital Spaces Hackathon", "1st place · LUT University, Finland"),
           ("31 OCT 2026", "India Book of Records", "1,200+ students building GenAI apps"),
           ("2026", "NPTEL Java · IIT KGP", "Elite + Gold · 91%")]
    bot = [("2026", "AI-Escape Room", "1st place · Dept. of IT"),
           ("2026", "AWS Builder Workshop", "Outstanding Achievement"),
           ("2026", "Startup Cell Programme", "Outstanding · Rising Rockers")]
    css = ".tl{stroke-dasharray:900;stroke-dashoffset:900;animation:draw 2.4s ease-out forwards}@keyframes draw{to{stroke-dashoffset:0}}"
    body = f'<line class="tl" x1="40" y1="160" x2="950" y2="160" stroke="url(#fireh)" stroke-width="2"/><path d="M950 154 l12 6 l-12 6z" fill="{ORANGE}"/>'
    for i, (d, t, s) in enumerate(top):
        x = 120 + i * 300
        body += (f'<g style="animation:rise .6s ease-out {0.3+i*0.4:.1f}s both"><line x1="{x}" y1="112" x2="{x}" y2="150" stroke="{RED}" stroke-opacity=".5"/>'
                 f'<circle cx="{x}" cy="160" r="8" fill="{CARD}" stroke="{AMBER if i==0 else RED}" stroke-width="2.5"/>'
                 f'<text class="mono" x="{x}" y="64" font-size="10.5" letter-spacing="2" fill="{RED}" font-weight="700" text-anchor="middle">{d}</text>'
                 f'<text class="sans" x="{x}" y="86" font-size="16" font-weight="700" fill="{TEXT}" text-anchor="middle">{escape(t)}</text>'
                 f'<text class="mono" x="{x}" y="104" font-size="10.5" fill="{MUTED}" text-anchor="middle">{escape(s)}</text></g>')
    for i, (d, t, s) in enumerate(bot):
        x = 270 + i * 300
        body += (f'<g style="animation:rise .6s ease-out {0.5+i*0.4:.1f}s both"><line x1="{x}" y1="170" x2="{x}" y2="206" stroke="{RED}" stroke-opacity=".5"/>'
                 f'<circle cx="{x}" cy="160" r="8" fill="{CARD}" stroke="{ORANGE}" stroke-width="2.5"/>'
                 f'<text class="mono" x="{x}" y="226" font-size="10.5" letter-spacing="2" fill="{ORANGE}" font-weight="700" text-anchor="middle">{d}</text>'
                 f'<text class="sans" x="{x}" y="248" font-size="16" font-weight="700" fill="{TEXT}" text-anchor="middle">{escape(t)}</text>'
                 f'<text class="mono" x="{x}" y="266" font-size="10.5" fill="{MUTED}" text-anchor="middle">{escape(s)}</text></g>')
    body += f'<circle cx="120" cy="160" r="15" fill="none" stroke="{AMBER}" style="animation:pulse 1.6s infinite"/>'
    save("wins.svg", frame(w, h, body, css, "WINS & RECOGNITION"))


# ---------------------------------------------------------------- stack
def stack():
    rows = [("LANGUAGES", ["Python", "TypeScript", "JavaScript", "Java", "C++", "C", "Kotlin", "SQL", "Luau"]),
            ("WEB", ["React", "Vite", "Node.js", "Express", "FastAPI", "Tailwind", "GSAP"]),
            ("3D · XR", ["Three.js", "React Three Fiber", "three-vrm", "Unity", "Blender"]),
            ("AI · VISION", ["Ollama", "Local LLMs", "RAG", "Gemini", "Pipecat", "YOLOv8", "OpenCV"]),
            ("DATA", ["PostgreSQL", "SQLite", "MongoDB", "Redis"]),
            ("SECURITY · OPS", ["Docker hardening", "WebAuthn", "OAuth 2.0", "Linux", "AWS", "Playwright"]),
            ("EMBEDDED", ["ESP32", "LoRa", "Bluetooth LE", "PlatformIO"])]
    w = 1000
    h = 70 + len(rows) * 42 + 20
    body = ""
    for r, (lab, items) in enumerate(rows):
        y = 64 + r * 42
        body += f'<text class="mono" x="32" y="{y+17}" font-size="10.5" letter-spacing="3" fill="{MUTED}">{lab}</text>'
        x = 190
        for j, it in enumerate(items):
            p, pw = pill(x, y, it, 12)
            body += f'<g style="animation:rise .5s ease-out {0.06*(r*3+j):.2f}s both">{p}</g>'
            x += pw + 10
    save("stack.svg", frame(w, h, body, "", "STACK"))


# ---------------------------------------------------------------- footer
def footer():
    w, h = 1000, 200
    css = """.r1{transform-origin:830px 100px;animation:spin 14s linear infinite}.r2{transform-origin:830px 100px;animation:spinr 22s linear infinite}"""
    body = f"""
<text class="lbl" x="48" y="62" style="letter-spacing:5px">LET'S BUILD</text>
<text class="sans" x="46" y="112" font-size="40" font-weight="800" fill="url(#fire)">Got something worth securing?</text>
<text class="mono" x="48" y="146" font-size="13" fill="{MUTED}">Open to software, full-stack and AI internships · Chennai / remote</text>
<circle cx="830" cy="100" r="80" fill="url(#glow)"/>
<g class="r1"><circle cx="830" cy="100" r="56" fill="none" stroke="{RED}" stroke-opacity=".45" stroke-dasharray="8 10"/><circle cx="886" cy="100" r="4" fill="{ORANGE}"/></g>
<g class="r2"><circle cx="830" cy="100" r="36" fill="none" stroke="url(#hot)" stroke-width="2" stroke-dasharray="30 80"/></g>
<text class="mono" x="830" y="107" font-size="20" font-weight="800" fill="{TEXT}" text-anchor="middle">&gt;<tspan fill="{RED}" style="animation:blink 1s steps(1) infinite">_</tspan></text>
"""
    save("footer.svg", frame(w, h, body, css, corner=False))


def divider():
    w, h = 1000, 24
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>.d{{animation:mv 4s ease-in-out infinite alternate}}@keyframes mv{{from{{transform:translateX(-260px)}}to{{transform:translateX(260px)}}}}@media (prefers-reduced-motion:reduce){{.d{{animation:none}}}}</style>
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{RED}" stop-opacity="0"/><stop offset=".5" stop-color="{RED}" stop-opacity=".55"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient></defs>
<rect x="40" y="11.5" width="920" height="1" fill="url(#l)"/>
<g class="d"><rect x="488" y="8" width="24" height="8" rx="4" fill="{ORANGE}"/></g>
</svg>
"""
    save("divider.svg", svg)


if __name__ == "__main__":
    hero(); stats(); card_genos_agent(); card_genos_room(); card_lora()
    card_voca(); card_sentinel(); card_monitor(); card_voidbound(); card_luxora()
    flow("flow-genos-agent.svg", "GENOS AGENT · HOW A CHANGE SHIPS",
         [("Ask", "plain request"), ("Plan", "agents split work"), ("Build", "isolated copy"),
          ("Prove", "tests + review"), ("Approve", "owner only"), ("Apply", "with recovery")],
         "EVERY CHANGE IS SANDBOXED · NOTHING LANDS WITHOUT THE OWNER")
    flow("flow-lora.svg", "HAZARD SYSTEM · FROM CAMERA TO DRIVER",
         [("See", "camera feed"), ("Track", "vehicles + distance"), ("Judge", "time to impact"),
          ("Broadcast", "LoRa radio tag"), ("Warn", "nearby drivers")],
         "WORKS OFF-GRID · BENCH-TESTED WITH ZERO PACKETS LOST")
    experience(); wins(); stack(); footer(); divider()
