#!/usr/bin/env python3
"""Generate animated SVG assets + pixel portrait for Emmanuel's GitHub profile.
All pixel pets are original generic kawaii designs drawn from maps below."""
import math, random, json, os
from PIL import Image, ImageEnhance

ROOT = os.path.expanduser("~/workspace/github-profile")
ASSETS = os.path.join(ROOT, "assets")
os.makedirs(ASSETS, exist_ok=True)
random.seed(42)

# ---------------- pixel pet templates (14 wide) ----------------
# B body, S secondary, A accent, E eye, W white, P cheek, M mouth, D dark, Y yellow
T = {}
T["cat"] = [
".BB........BB.",
".BAB......BAB.",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BBEEBBBBBBEEBB",
"BPPBBBBBBBBPPB",
"BBBBBBMMBBBBBB",
"BBBBBBBBBBBBBB",
".BBBBBBBBBBBB.",
"..BBBBBBBBBB..",
]
T["bunny"] = [
"..BB......BB..",
"..BAB....BAB..",
"..BAB....BAB..",
"..BBBBBBBBBB..",
".BBBBBBBBBBBB.",
".BBEEBBBBEEBB.",
".BPPBBMMBBPPB.",
".BBBBBBBBBBBB.",
"..BBBBBBBBBB..",
"...BBBBBBBB...",
]
T["bear"] = [
".BBB......BBB.",
".BABB....BBAB.",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BBEEBBBBBBEEBB",
"BPPBBSSSSBBPPB",
"BBBBBSMMSBBBBB",
"BBBBBSSSSBBBBB",
".BBBBBBBBBBBB.",
"..BBBBBBBBBB..",
]
T["frog"] = [
"..WWW....WWW..",
"..WEW....WEW..",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BBBBBBBBBBBBBB",
"BPPBBBBBBBBPPB",
"BBBMMMMMMMMBBB",
"BBBBBBBBBBBBBB",
".BBBBBBBBBBBB.",
"..BBB....BBB..",
]
T["penguin"] = [
"....DDDDDD....",
"..DDDDDDDDDD..",
".DDWWWWWWWWDD.",
".DWEWWWWWEWD..",
".DWWWWYYWWWD..",
".DDWWWWWWDD...",
".DWWWWWWWWWD..",
".DWWWWWWWWWD..",
"..DDDDDDDD....",
"...YY..YY.....",
]
# fix penguin widths by padding later
T["chick"] = [
"......AA......",
".....BBBB.....",
"...BBBBBBBB...",
"..BBBBBBBBBB..",
"..BBEEBBEEBB..",
"..BPPBAA BPPB.".replace(" ","B"),
"..BBBBBBBBBB..",
"...BBBBBBBB...",
"....BBBBBB....",
"....AA..AA....",
]
T["fox"] = [
".BB........BB.",
".BAB......BAB.",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BBEEBBBBBBEEBB",
"BPPSSSSSSSSPPB",
"BBBSSSMMSSBBB.",
".BBSSSSSSSSBB.",
"..BBBBBBBBBB..",
"...BBBBBBBB...",
]
T["panda"] = [
".DDD......DDD.",
".DDDD....DDDD.",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BBDDBBBB BDDBB".replace(" ","B"),
"BBDEBBBBBEDBB.",
"BPPBBMMBBPPBB.",
"BBBBBBBBBBBBBB",
".BBBBBBBBBBBB.",
"..BBBBBBBBBB..",
]
T["axolotl"] = [
"AA..........AA",
"AAA.BBBBBB.AAA",
".AABBBBBBBBAA.",
"..BBBBBBBBBB..",
"..BBEEBBEEBB..",
"AA BPPMMPPB AA".replace(" ","B"),
"AAA.BBBBBB.AAA",
".AA.BBBBBB.AA.",
"....BBBBBB....",
"....BB..BB....",
]
T["mushroom"] = [
"....AAAAAA....",
"..AAWWAAAAAA..",
".AAAAAAWWAAAA.",
".AAWWAAAAAAAA.",
"AAAAAAAAAAAAAA",
"...SSSSSSSS...",
"...SEESSSEES..",
"...SPPMMPP S..".replace(" ","S"),
"...SSSSSSSS...",
"....SSSSSS....",
]
T["ghost"] = [
"....BBBBBB....",
"..BBBBBBBBBB..",
".BBBBBBBBBBBB.",
".BBEEBBBBEEBB.",
".BPPBBMMBBPPB.",
".BBBBBBBBBBBB.",
".BBBBBBBBBBBB.",
".BBBBBBBBBBBB.",
".BB.BB..BB.BB.",
".B...B..B...B.",
]
T["robot"] = [
"......AA......",
"......BB......",
"...BBBBBBBB...",
"..BBBBBBBBBB..",
"..BDDDDDDDDB..",
"..BDAADD AADB.".replace(" ","D"),
"..BDDDDDDDDB..",
"..BBAAAAAABB..",
"...BBBBBBBB...",
"...BB....BB...",
]
T["pig"] = [
".BBB......BBB.",
".BABB....BBAB.",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BBEEBBBBBBEEBB",
"BPPBSSSSSSBPPB",
"BBBBSEESSBBBBB",
"BBBBSSSSSSBBBB",
".BBBBBBBBBBBB.",
"..BBBBBBBBBB..",
]
T["owl"] = [
".BB........BB.",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BBWWWBBBBWWWBB",
"BBWEWBBBBWEWBB",
"BPPBBBAABBBPPB",
"BBBBBBBBBBBBBB",
".BSSBBBBBBSSB.",
".BBBBBBBBBBBB.",
"..AA......AA..",
]
T["octopus"] = [
"....BBBBBB....",
"..BBBBBBBBBB..",
".BBBBBBBBBBBB.",
".BBEEBBBBEEBB.",
".BPPBBMMBBPPB.",
".BBBBBBBBBBBB.",
"BBBBBBBBBBBBBB",
"BB.BB.BB.BB.BB",
"BB.BB.BB.BB.BB",
"..............",
]
T["bee"] = [
"..A........A..",
"...A......A...",
".WWBBBBBBBBWW.",
"WWWWBBBBBBWWWW",
".WWBEEBBEEBWW.",
"...BPPMMPPB...",
"...DDDDDDDD...",
"...BBBBBBBB...",
"...DDDDDDDD...",
"....BBBBBB....",
]
T["koala"] = [
"SSS........SSS",
"SSSS......SSSS",
"SSBBBBBBBBBBSS",
".BBBBBBBBBBBB.",
".BBEEBBBBEEBB.",
".BPPBDDDDBPPB.",
".BBBBDDDDBBBB.",
".BBBBBBBBBBBB.",
"..BBBBBBBBBB..",
"...BBBBBBBB...",
]
T["strawberry"] = [
".....AAAA.....",
"...AA.AA.AA...",
"..BBBBBBBBBB..",
".BBWBBBBBBWBB.",
".BBBBEEBBEEBB.",
"BBPPBBMMBBPPBB",
".BBWBBBBBBWBB.",
"..BBBBBBBBBB..",
"...BBBBBBBB...",
".....BBBB.....",
]
T["cactus"] = [
"......AA......",
".....BBBB.....",
".BB..BBBB..BB.",
".BB..BEEB..BB.",
".BBB.BBBB.BBB.",
"..BBBBBBBBBB..",
"....BPPPPB....",
"....BBBBBB....",
"....BBBBBB....",
"...SSSSSSSS...",
]
T["whale"] = [
"......A.A.....",
".......A......",
"...BBBBBBBB...",
".BBBBBBBBBBBBB",
"BBBBEEBBBBBBBB",
"BPPBBBBBBBBBBB",
"BBBSSSSSSSSBBB",
".BBSSSSSSSSB..",
"..BBBBBBBB....",
"..............",
]
T["dino"] = [
".....A..A.....",
"....BBBBBB....",
"...BBBBBBBB...",
"..BBEEBBBBBB..",
"..BBBBBBSSSB..",
"..BPPBBBSSSB..",
"...BBBBBBBB...",
"...BSSSSSSB...",
"...BBBBBBBB...",
"...BB....BB...",
]
T["slime"] = [
"......BB......",
"....BBBBBB....",
"..BBBBBBBBBB..",
".BBBBBBBBBBBB.",
".BBEEBBBBEEBB.",
"BPPBBMMMMBBPPB",
"BBBBBBBBBBBBBB",
"BBBBBBBBBBBBBB",
".BBBBBBBBBBBB.",
"..BBBBBBBBBB..",
]
T["bat"] = [
".BB........BB.",
".BAB......BAB.",
"BBBBBBBBBBBBBB",
"BBBEEBBBBEEBBB",
"ABPPBBMMBBPPBA",
"AABBBWWWWBBBAA",
"AA.BBBBBBBB.AA",
"A...BBBBBB...A",
".....B..B.....",
"..............",
]
T["turtle"] = [
"......SSSS....",
".....SEESSS...",
"..AAAAAAAA....",
".AAWAAAAWAAA..",
".AAAAAAAAAAAA.",
"AAWAAAAAAWAAAA",
".AAAAAAAAAAAA.",
"..BBBBBBBBBB..",
"..BB......BB..",
"..............",
]
T["unicorn"] = [
"......YY......",
".....BBBB.....",
"....ABBBBBA...",
"...ABBBBBBBA..",
"...BBEEBBEEB..",
"...BPPMMPPB...",
"...BBBBBBBB...",
"....SSSSSS....",
"....S....S....",
"...SS....SS...",
]

BOW = ["AA.AA", "AAAAA", "AA.AA"]

# name, template, palette overrides, bow?
PETS = [
 ("Mochi",   "cat",     dict(B="#FFF1F6", A="#FF6EC7", P="#FFB3D9"), True),
 ("Sakura",  "cat",     dict(B="#FFB3D9", A="#FF2E93", P="#FF8FBE"), True),
 ("Violet",  "cat",     dict(B="#C4B5FD", A="#7C3AED", P="#E9D5FF"), True),
 ("Minty",   "cat",     dict(B="#A7F3D0", A="#059669", P="#FBCFE8"), True),
 ("Sky",     "cat",     dict(B="#BAE6FD", A="#0284C7", P="#FBCFE8"), True),
 ("Peach",   "cat",     dict(B="#FED7AA", A="#EA580C", P="#FDBA74"), True),
 ("Cocoa",   "cat",     dict(B="#B08968", A="#FFD166", P="#E6CCB2"), True),
 ("Noir",    "cat",     dict(B="#3F3F56", A="#FF6EC7", P="#8B8BA7"), True),
 ("Bunny",   "bunny",   dict(B="#FCE7F3", A="#FF6EC7", P="#F9A8D4"), False),
 ("Lavender","bunny",   dict(B="#DDD6FE", A="#8B5CF6", P="#FBCFE8"), True),
 ("Honey",   "bear",    dict(B="#D97706", A="#FDE68A", S="#FEF3C7", P="#F59E0B"), False),
 ("Pudding", "bear",    dict(B="#FDE68A", A="#FF6EC7", S="#FFFBEB", P="#FCA5A5"), True),
 ("Kero",    "frog",    dict(B="#4ADE80", P="#F9A8D4"), False),
 ("Pingu",   "penguin", dict(D="#1E293B", Y="#F59E0B"), False),
 ("Piyo",    "chick",   dict(B="#FDE047", A="#F97316", P="#FDBA74"), False),
 ("Rusty",   "fox",     dict(B="#F97316", A="#7C2D12", S="#FFF7ED", P="#FDBA74"), False),
 ("Bao",     "panda",   dict(B="#FFFFFF", D="#1F2937", P="#FBCFE8"), True),
 ("Lottie",  "axolotl", dict(B="#FBCFE8", A="#FF6EC7", P="#F472B6"), False),
 ("Shroomie","mushroom",dict(A="#EF4444", S="#FEF3C7", P="#FCA5A5"), False),
 ("Boo",     "ghost",   dict(B="#F8FAFC", P="#F9A8D4"), True),
 ("Bit",     "robot",   dict(B="#94A3B8", D="#0F172A", A="#22D3EE", P="#22D3EE"), False),
 ("Piglet",  "pig",     dict(B="#F9A8D4", A="#EC4899", S="#FBCFE8", P="#F472B6"), True),
 ("Hoot",    "owl",     dict(B="#8B5CF6", A="#F59E0B", S="#DDD6FE", P="#F9A8D4"), False),
 ("Tako",    "octopus", dict(B="#F472B6", P="#FBCFE8"), True),
 ("Buzzy",   "bee",     dict(B="#FDE047", D="#1F2937", A="#1F2937", P="#FDBA74"), False),
 ("Koko",    "koala",   dict(B="#9CA3AF", S="#E5E7EB", D="#374151", P="#FBCFE8"), False),
 ("Berry",   "strawberry", dict(B="#F43F5E", A="#22C55E", P="#FDA4AF"), False),
 ("Spike",   "cactus",  dict(B="#22C55E", A="#FF6EC7", S="#D97706", P="#86EFAC"), False),
 ("Wally",   "whale",   dict(B="#38BDF8", S="#E0F2FE", A="#BAE6FD", P="#F9A8D4"), False),
 ("Dino",    "dino",    dict(B="#34D399", A="#F59E0B", S="#D1FAE5", P="#F9A8D4"), False),
 ("Jelly",   "slime",   dict(B="#67E8F9", P="#F9A8D4"), True),
 ("Echo",    "bat",     dict(B="#7C3AED", A="#4C1D95", P="#C4B5FD"), False),
 ("Shelly",  "turtle",  dict(A="#059669", S="#A7F3D0", B="#34D399"), False),
 ("Stardust","unicorn", dict(B="#FFFFFF", A="#FF6EC7", S="#FBCFE8", Y="#F59E0B", P="#F9A8D4"), False),
]

BASE_PAL = dict(B="#FBCFE8", S="#FFFFFF", A="#FF6EC7", E="#1F2937", W="#FFFFFF",
                P="#F9A8D4", M="#BE185D", D="#1F2937", Y="#FDE047")

def pet_rects(template, pal, px, bow=False):
    """Return SVG rect markup for a pet at origin, pixel size px. Merge horizontal runs."""
    rows = T[template]
    out = []
    grid = [list(r.ljust(14, "."))[:14] for r in rows]
    if bow:
        for dy, brow in enumerate(BOW):
            for dx, ch in enumerate(brow):
                if ch == "A":
                    x, y = 9 + dx, dy
                    if 0 <= y < len(grid) and x < 14:
                        grid[y][x] = "A"
    for y, row in enumerate(grid):
        x = 0
        while x < 14:
            ch = row[x]
            if ch == ".":
                x += 1; continue
            x0 = x
            while x < 14 and row[x] == ch:
                x += 1
            color = pal.get(ch, BASE_PAL.get(ch, "#FF6EC7"))
            out.append(f'<rect x="{x0*px}" y="{y*px}" width="{(x-x0)*px}" height="{px}" fill="{color}"/>')
    return "".join(out)

def pet_group(pet, x, y, px, cls="pet", delay=0.0, dur=2.4):
    name, tpl, over, bow = pet
    pal = dict(BASE_PAL); pal.update(over)
    return (f'<g transform="translate({x},{y})"><g class="{cls}" '
            f'style="animation-delay:{delay:.2f}s;animation-duration:{dur:.2f}s">'
            f'<title>{name}</title>{pet_rects(tpl, pal, px, bow)}</g></g>')

# ---------- contact sheet PNG for visual check ----------
def contact_sheet():
    cols, cell, px = 6, 150, 8
    rows = math.ceil(len(PETS)/cols)
    img = Image.new("RGB", (cols*cell, rows*cell), (13,17,23))
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    for i, pet in enumerate(PETS):
        name, tpl, over, bow = pet
        pal = dict(BASE_PAL); pal.update(over)
        grid = [list(r.ljust(14,"."))[:14] for r in T[tpl]]
        if bow:
            for dy,brow in enumerate(BOW):
                for dx,ch in enumerate(brow):
                    if ch=="A" and 9+dx<14: grid[dy][9+dx]="A"
        ox, oy = (i%cols)*cell+18, (i//cols)*cell+14
        for yy,row in enumerate(grid):
            for xx,ch in enumerate(row):
                if ch==".": continue
                c = pal.get(ch, BASE_PAL.get(ch,"#FF6EC7")).lstrip("#")
                rgb = tuple(int(c[j:j+2],16) for j in (0,2,4))
                d.rectangle([ox+xx*px, oy+yy*px, ox+(xx+1)*px-1, oy+(yy+1)*px-1], fill=rgb)
        d.text((ox, oy+10*px+6), name, fill=(255,255,255))
    img.save("/tmp/pets-contact.png")
    print("contact", img.size, len(PETS), "pets")

# ---------- shared SVG bits ----------
def stars(w, h, n=90, seed=7):
    rnd = random.Random(seed); out=[]
    cols = ["#FFFFFF","#FFD6F2","#A5F3FC","#DDD6FE","#FDE68A"]
    for i in range(n):
        x,y = rnd.uniform(8,w-8), rnd.uniform(8,h-8)
        r = rnd.choice([1,1.4,1.8,2.4]); c = rnd.choice(cols)
        d = rnd.uniform(0,3)
        out.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" style="animation-delay:{d:.1f}s"/>')
    return "".join(out)

def heart(x,y,s,color,delay):
    return (f'<g transform="translate({x},{y}) scale({s})"><path class="floaty" style="animation-delay:{delay}s" '
            f'd="M0 4 C0 1 3 -2 6 0 C9 -2 12 1 12 4 C12 8 6 11 6 13 C6 11 0 8 0 4Z" fill="{color}" opacity=".85"/></g>')

def sparkle(x,y,s,color,delay):
    return (f'<path class="tw" style="animation-delay:{delay}s" transform="translate({x},{y}) scale({s})" '
            f'd="M6 0 L7.5 4.5 L12 6 L7.5 7.5 L6 12 L4.5 7.5 L0 6 L4.5 4.5Z" fill="{color}"/>')

FONT = 'font-family="Segoe UI,system-ui,-apple-system,Helvetica,Arial,sans-serif"'

# ---------- banner ----------
def banner():
    W,H = 1200,380
    roles = ["Fintech &amp; payments engineer","USSD gateway builder","TypeScript · Node · Fastify",
             "M-Pesa Daraja integrator","Pixel-pet collector"]
    role_svg = "".join(
        f'<text class="role" style="animation-delay:{i*3}s" x="600" y="252" text-anchor="middle" '
        f'font-size="27" font-weight="600" fill="#A5F3FC" {FONT}>{r}</text>' for i,r in enumerate(roles))
    walkers = ""
    for i, idx in enumerate([0,1,8,13,17,24]):
        pet = PETS[idx]
        walkers += (f'<g class="walk" style="animation-delay:{-i*4.5}s"><g transform="translate(0,326)">'
                    f'<g class="pet" style="animation-delay:{i*0.3:.1f}s;animation-duration:0.9s">'
                    f'{pet_rects(pet[1], {**BASE_PAL, **pet[2]}, 5, pet[3])}</g></g></g>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Emmanuel Nyakoe — Software Developer">
<style>
 .tw{{animation:tw 2.6s ease-in-out infinite}}
 @keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
 .pet{{animation:bob 1s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
 @keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-7px)}}}}
 .walk{{animation:walk 27s linear infinite}}
 @keyframes walk{{from{{transform:translateX(-90px)}}to{{transform:translateX(1260px)}}}}
 .role{{opacity:0;animation:role 15s ease-in-out infinite}}
 @keyframes role{{0%{{opacity:0;transform:translateY(10px)}}4%,17%{{opacity:1;transform:translateY(0)}}21%,100%{{opacity:0;transform:translateY(-10px)}}}}
 .floaty{{animation:floaty 4s ease-in-out infinite}}
 @keyframes floaty{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-12px)}}}}
 .aurora{{animation:drift 14s ease-in-out infinite alternate}}
 @keyframes drift{{from{{transform:translateX(-40px)}}to{{transform:translateX(40px)}}}}
 .cursor{{animation:blink 1s steps(1) infinite}}
 @keyframes blink{{50%{{opacity:0}}}}
</style>
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#0D1117"/><stop offset=".55" stop-color="#1B1035"/><stop offset="1" stop-color="#2A0A2E"/>
 </linearGradient>
 <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#FF6EC7"/><stop offset=".45" stop-color="#A78BFA"/><stop offset=".75" stop-color="#22D3EE"/><stop offset="1" stop-color="#34D399"/>
 </linearGradient>
 <radialGradient id="glowP"><stop offset="0" stop-color="#FF6EC7" stop-opacity=".55"/><stop offset="1" stop-color="#FF6EC7" stop-opacity="0"/></radialGradient>
 <radialGradient id="glowC"><stop offset="0" stop-color="#22D3EE" stop-opacity=".45"/><stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>
 <radialGradient id="glowV"><stop offset="0" stop-color="#7C3AED" stop-opacity=".6"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></radialGradient>
 <clipPath id="round"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>
<g clip-path="url(#round)">
 <rect width="{W}" height="{H}" fill="url(#bg)"/>
 <g class="aurora"><ellipse cx="240" cy="40" rx="420" ry="190" fill="url(#glowP)"/>
 <ellipse cx="980" cy="330" rx="460" ry="200" fill="url(#glowC)"/>
 <ellipse cx="640" cy="150" rx="520" ry="230" fill="url(#glowV)"/></g>
 {stars(W,H,110,11)}
 {heart(120,90,1.6,"#FF6EC7",0)}{heart(1050,80,1.3,"#FF8FBE",1.2)}{heart(980,180,1.0,"#F472B6",2.1)}
 {sparkle(200,180,1.4,"#FDE68A",.4)}{sparkle(1020,250,1.2,"#A5F3FC",1.6)}{sparkle(90,240,1.1,"#DDD6FE",2.4)}
 <text x="600" y="86" text-anchor="middle" font-size="21" letter-spacing="6" fill="#F9A8D4" {FONT}>♥ HELLO WORLD, I’M ♥</text>
 <text x="600" y="162" text-anchor="middle" font-size="76" font-weight="800" letter-spacing="2" fill="url(#name)" {FONT}>EMMANUEL NYAKOE</text>
 <text x="600" y="204" text-anchor="middle" font-size="24" fill="#E6EDF3" {FONT}>Software Developer @ Nemtel Systems · Nakuru, Kenya</text>
 {role_svg}
 <g {FONT} font-size="16" font-weight="700">
  <rect x="352" y="272" width="150" height="34" rx="17" fill="#FF6EC7"/><text x="427" y="294" text-anchor="middle" fill="#1B1035">OPEN TO WORK</text>
  <rect x="514" y="272" width="172" height="34" rx="17" fill="none" stroke="#22D3EE" stroke-width="2"/><text x="600" y="294" text-anchor="middle" fill="#A5F3FC">106+ PUBLIC REPOS</text>
  <rect x="698" y="272" width="150" height="34" rx="17" fill="none" stroke="#A78BFA" stroke-width="2"/><text x="773" y="294" text-anchor="middle" fill="#DDD6FE">FINTECH · USSD</text>
 </g>
 <rect x="0" y="338" width="{W}" height="42" fill="#0D1117" opacity=".55"/>
 {walkers}
</g>
<rect width="{W}" height="{H}" rx="24" fill="none" stroke="#FF6EC7" stroke-opacity=".45" stroke-width="2"/>
</svg>'''
    open(f"{ASSETS}/banner.svg","w").write(svg)
    print("banner", len(svg))

# ---------- pets sanctuary ----------
def sanctuary():
    cols = 6; rows = math.ceil(len(PETS)/cols)
    cell_w, cell_h, px = 196, 168, 9
    W = cols*cell_w + 24; H = rows*cell_h + 108
    cells = ""
    for i, pet in enumerate(PETS):
        cx = 12 + (i%cols)*cell_w; cy = 84 + (i//cols)*cell_h
        pet_w = 14*px
        cells += f'<rect x="{cx+6}" y="{cy}" width="{cell_w-12}" height="{cell_h-14}" rx="18" fill="#161B2E" stroke="#2E2A4A"/>'
        cells += pet_group(pet, cx + (cell_w-pet_w)//2, cy+18, px,
                           delay=(i%7)*0.28, dur=2.0+(i%5)*0.35)
        cells += (f'<text x="{cx+cell_w//2}" y="{cy+cell_h-30}" text-anchor="middle" font-size="17" '
                  f'font-weight="600" fill="#E6EDF3" {FONT}>{pet[0]}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Pixel Pet Sanctuary — {len(PETS)} original kawaii pixel pets">
<style>
 .pet{{animation:bob 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
 @keyframes bob{{0%,100%{{transform:translateY(0) rotate(-1.5deg)}}50%{{transform:translateY(-9px) rotate(1.5deg)}}}}
 .tw{{animation:tw 2.6s ease-in-out infinite}} @keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#0D1117"/><stop offset=".6" stop-color="#1B1035"/><stop offset="1" stop-color="#2A0A2E"/></linearGradient>
 <linearGradient id="ttl" x1="0" x2="1"><stop offset="0" stop-color="#FF6EC7"/><stop offset=".5" stop-color="#A78BFA"/><stop offset="1" stop-color="#22D3EE"/></linearGradient>
 <clipPath id="round"><rect width="{W}" height="{H}" rx="24"/></clipPath></defs>
<g clip-path="url(#round)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
{stars(W,H,80,23)}
<text x="{W//2}" y="50" text-anchor="middle" font-size="36" font-weight="800" letter-spacing="3" fill="url(#ttl)" {FONT}>♥ PIXEL PET SANCTUARY ♥</text>
{cells}
</g><rect width="{W}" height="{H}" rx="24" fill="none" stroke="#A78BFA" stroke-opacity=".45" stroke-width="2"/></svg>'''
    open(f"{ASSETS}/pixel-pets.svg","w").write(svg)
    print("sanctuary", W, H, len(svg))

# ---------- portrait ----------
PHOTO = os.path.expanduser("~/workspace/user/media_library/image/WhatsApp_Image_2026-12-07_at_8.40.57_PM.jpeg")
def portrait():
    im = Image.open(PHOTO).convert("RGB")
    crop = im.crop((210, 40, 1230, 1380))          # face + beanie, 1020x1340
    crop = ImageEnhance.Color(crop).enhance(1.12)
    crop = ImageEnhance.Contrast(crop).enhance(1.05)
    GW, GH = 64, 84
    small = crop.resize((GW, GH), Image.LANCZOS)
    q = small.quantize(colors=56, method=Image.MEDIANCUT).convert("RGB")
    # PNG pixel-art version
    png = q.resize((GW*10, GH*10), Image.NEAREST)
    bg = Image.new("RGB", (GW*10+40, GH*10+40), (13,17,23)); bg.paste(png,(20,20))
    bg.save(f"{ASSETS}/pixel-portrait.png")
    # SVG dots: skip near-black background, wave animation buckets
    px = 9; W, H = GW*px+48, GH*px+96
    dots = []
    data = []
    for y in range(GH):
        for x in range(GW):
            r,g,b = q.getpixel((x,y))
            lum = 0.299*r+0.587*g+0.114*b
            data.append([x,y,r,g,b])
            if lum < 26:  # black backdrop -> faint star-dot occasionally
                if (x*7+y*13) % 29 == 0:
                    dots.append(f'<circle class="tw" cx="{24+x*px+4}" cy="{64+y*px+4}" r="1.6" fill="#A78BFA" style="animation-delay:{(x+y)%5*0.5:.1f}s"/>')
                continue
            bucket = (x+y) % 8
            rad = 3.4 + min(1.2, lum/220)
            dots.append(f'<circle class="d b{bucket}" cx="{24+x*px+4}" cy="{64+y*px+4}" r="{rad:.1f}" fill="#{r:02x}{g:02x}{b:02x}"/>')
    bucket_css = "".join(f".b{i}{{animation-delay:{i*0.22:.2f}s}}" for i in range(8))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Emmanuel as animated pixel dots">
<style>
 .d{{animation:pulse 3.2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
 @keyframes pulse{{0%,100%{{transform:scale(1);opacity:.92}}50%{{transform:scale(1.28);opacity:1}}}}
 {bucket_css}
 .tw{{animation:tw 2.6s ease-in-out infinite}} @keyframes tw{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}
</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#0D1117"/><stop offset="1" stop-color="#241038"/></linearGradient>
 <linearGradient id="ttl" x1="0" x2="1"><stop offset="0" stop-color="#FF6EC7"/><stop offset="1" stop-color="#22D3EE"/></linearGradient>
 <clipPath id="round"><rect width="{W}" height="{H}" rx="24"/></clipPath></defs>
<g clip-path="url(#round)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
<text x="{W//2}" y="40" text-anchor="middle" font-size="24" font-weight="800" letter-spacing="4" fill="url(#ttl)" {FONT}>PIXEL EMMANUEL</text>
{''.join(dots)}
</g><rect width="{W}" height="{H}" rx="24" fill="none" stroke="#FF6EC7" stroke-opacity=".5" stroke-width="2"/></svg>'''
    open(f"{ASSETS}/pixel-portrait.svg","w").write(svg)
    json.dump({"w":GW,"h":GH,"dots":data}, open("/tmp/portrait-dots.json","w"))
    print("portrait", W, H, len(svg), "dots", len(dots))

# ---------- footer + divider ----------
def footer():
    W,H = 1200,240
    pets = "".join(pet_group(PETS[idx], 90+n*128, 142, 5, delay=n*0.3, dur=1.8+(n%3)*0.4)
                   for n, idx in enumerate([0,1,8,12,13,17,19,23]))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for visiting">
<style>
 .pet{{animation:bob 2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
 @keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-8px)}}}}
 .tw{{animation:tw 2.6s ease-in-out infinite}} @keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
 .wave{{animation:slide 9s linear infinite}} @keyframes slide{{from{{transform:translateX(0)}}to{{transform:translateX(-600px)}}}}
</style>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#2A0A2E"/><stop offset=".55" stop-color="#1B1035"/><stop offset="1" stop-color="#0D1117"/></linearGradient>
 <linearGradient id="ttl" x1="0" x2="1"><stop offset="0" stop-color="#FF6EC7"/><stop offset=".5" stop-color="#A78BFA"/><stop offset="1" stop-color="#34D399"/></linearGradient>
 <clipPath id="round"><rect width="{W}" height="{H}" rx="24"/></clipPath></defs>
<g clip-path="url(#round)"><rect width="{W}" height="{H}" fill="url(#bg)"/>
{stars(W,H,60,31)}
<g class="wave" opacity=".5"><path d="M0 40 Q150 4 300 40 T600 40 T900 40 T1200 40 T1500 40 T1800 40 V0 H0Z" fill="#7C3AED"/></g>
<text x="600" y="92" text-anchor="middle" font-size="38" font-weight="800" fill="url(#ttl)" {FONT}>Thanks for stopping by!</text>
<text x="600" y="126" text-anchor="middle" font-size="20" fill="#E6EDF3" {FONT}>Let’s build something reliable, beautiful — and a little bit kawaii.</text>
{pets}
</g><rect width="{W}" height="{H}" rx="24" fill="none" stroke="#22D3EE" stroke-opacity=".4" stroke-width="2"/></svg>'''
    open(f"{ASSETS}/footer.svg","w").write(svg)
    print("footer", len(svg))

def divider():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="28" viewBox="0 0 1200 28" role="img" aria-label="divider">
<style>.dash{animation:move 3s linear infinite}@keyframes move{to{stroke-dashoffset:-120}}
.tw{animation:tw 2s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.3}50%{opacity:1}}</style>
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#FF6EC7"/><stop offset=".35" stop-color="#A78BFA"/><stop offset=".7" stop-color="#22D3EE"/><stop offset="1" stop-color="#34D399"/></linearGradient></defs>
<line x1="10" y1="14" x2="1190" y2="14" stroke="url(#g)" stroke-width="3" stroke-linecap="round" stroke-dasharray="26 14" class="dash"/>
<path class="tw" transform="translate(594,7) scale(1.2)" d="M6 0 L7.5 4.5 L12 6 L7.5 7.5 L6 12 L4.5 7.5 L0 6 L4.5 4.5Z" fill="#FDE68A"/>
<circle class="tw" cx="300" cy="14" r="4" fill="#FF6EC7"/><circle class="tw" cx="900" cy="14" r="4" fill="#22D3EE" style="animation-delay:1s"/>
</svg>'''
    open(f"{ASSETS}/divider.svg","w").write(svg)
    print("divider", len(svg))

if __name__ == "__main__":
    contact_sheet(); banner(); sanctuary(); portrait(); footer(); divider()
    # export pet data for interactive page
    pets_js = []
    for name,tpl,over,bow in PETS:
        grid=[r.ljust(14,".")[:14] for r in T[tpl]]
        if bow:
            g=[list(r) for r in grid]
            for dy,brow in enumerate(BOW):
                for dx,ch in enumerate(brow):
                    if ch=="A" and 9+dx<14: g[dy][9+dx]="A"
            grid=["".join(r) for r in g]
        pets_js.append({"name":name,"grid":grid,"pal":{**BASE_PAL,**over}})
    json.dump(pets_js, open("/tmp/pets.json","w"))
