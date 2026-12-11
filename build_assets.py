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
FONT = 'font-family="Segoe UI,system-ui,-apple-system,Helvetica,Arial,sans-serif"'
MONO = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'

def twinkles(w, h, n=40, seed=7, xmax=None):
    """Flat white/grey square sparkles (flat colour, sharp corners)."""
    rnd = random.Random(seed); out = []
    for i in range(n):
        x = rnd.uniform(10, (xmax or w) - 10); y = rnd.uniform(10, h - 10)
        s = rnd.choice([3, 4, 5]); c = rnd.choice(["#FFFFFF", "#9A9A9A", "#5A5A5A"])
        out.append(f'<rect class="tw" x="{x:.0f}" y="{y:.0f}" width="{s}" height="{s}" '
                   f'fill="{c}" style="animation-delay:{rnd.uniform(0,3):.1f}s"/>')
    return "".join(out)

# ---------- B/W transparent pixel portrait ----------
PHOTO = os.path.expanduser("~/workspace/user/media_library/image/WhatsApp_Image_2026-12-07_at_8.40.57_PM.jpeg")

def portrait_cells(GW):
    """Return (GW, GH, [(x, y, gray)]) — foreground only, background removed.
    Edge flood-fill on near-black pixels removes the black backdrop; the
    remaining head/beanie/glasses become chunky grayscale pixels."""
    from collections import deque
    from PIL import ImageOps
    im = Image.open(PHOTO).convert("RGB").crop((210, 40, 1230, 1380))
    gray = ImageOps.autocontrast(im.convert("L"), cutoff=0)
    W, H = gray.size; px = gray.load()
    bg = bytearray(W * H); dq = deque()
    def seed(x, y):
        if px[x, y] < 18 and not bg[y * W + x]:
            bg[y * W + x] = 1; dq.append((x, y))
    for x in range(W):
        seed(x, 0); seed(x, H - 1)
    for y in range(H):
        seed(0, y); seed(W - 1, y)
    while dq:
        x, y = dq.popleft()
        for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
            if 0 <= nx < W and 0 <= ny < H and not bg[ny * W + nx] and px[nx, ny] < 18:
                bg[ny * W + nx] = 1; dq.append((nx, ny))
    mask = Image.frombytes("L", (W, H), bytes(0 if b else 255 for b in bg))
    GH = round(GW * H / W)
    small = gray.resize((GW, GH), Image.LANCZOS)
    m = mask.resize((GW, GH), Image.LANCZOS)
    cells = []
    for y in range(GH):
        for x in range(GW):
            if m.getpixel((x, y)) < 110:
                continue
            v = small.getpixel((x, y))
            v = int(255 * (v / 255) ** 1.35)                 # deepen midtones
            v = int(round(v / 255 * 11) / 11 * 255)          # 12 gray levels
            cells.append((x, y, v))
    return GW, GH, cells

def gray_for(v, mode):
    """Map source gray to display gray. dark = light grays for black/dark
    backgrounds; light = dark grays for white/light backgrounds."""
    return int(52 + v * 0.80) if mode == "dark" else int(15 + v * 0.66)

def cells_svg(cells, px, mode, ox=0, oy=0, anim=True):
    """Chunky square pixels with a 1px gap so every pixel stays visible."""
    # No run-merging: every pixel is its own square with a gap, so the
    # pixel grid stays clearly visible at README size.
    out = []
    for x, y, v in cells:
        g = gray_for(v, mode)
        cls = f' class="px b{(x + y) % 8}"' if anim else ""
        out.append(f'<rect{cls} x="{ox + x * px}" y="{oy + y * px}" '
                   f'width="{px - 1}" height="{px - 1}" fill="#{g:02x}{g:02x}{g:02x}"/>')
    return "".join(out)

PX_CSS = (".px{animation:pxwave 3.6s ease-in-out infinite}"
          "@keyframes pxwave{0%,100%{opacity:.88}50%{opacity:1}}"
          + "".join(f".b{i}{{animation-delay:{i * 0.24:.2f}s}}" for i in range(8)))

def portrait():
    GW, GH, cells = portrait_cells(52)
    px = 7; W, H = GW * px, GH * px
    for mode, fname in (("dark", "pixel-portrait-dark.svg"),
                        ("light", "pixel-portrait-light.svg"),
                        ("dark", "pixel-portrait.svg")):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
               f'viewBox="0 0 {W} {H}" role="img" '
               f'aria-label="Emmanuel Nyakoe as black-and-white pixels, no background">'
               f'<style>{PX_CSS}</style>{cells_svg(cells, px, mode)}</svg>')
        open(f"{ASSETS}/{fname}", "w").write(svg)
        print(fname, W, H, len(svg))
    # Transparent grayscale PNG (chunky pixels, no background)
    from PIL import ImageDraw
    cell = 12
    png = Image.new("RGBA", (GW * cell, GH * cell), (0, 0, 0, 0))
    d = ImageDraw.Draw(png)
    for x, y, v in cells:
        g = gray_for(v, "dark")
        d.rectangle([x * cell, y * cell, x * cell + cell - 2, y * cell + cell - 2],
                    fill=(g, g, g, 255))
    png.save(f"{ASSETS}/pixel-portrait.png")
    json.dump({"w": GW, "h": GH,
               "dots": [[x, y, gray_for(v, "dark")] for x, y, v in cells]},
              open("/tmp/portrait-dots.json", "w"))
    print("portrait png", png.size, "cells", len(cells))

# ---------- banner: flat black sharp-corner card, portrait inside ----------
def banner():
    W, H = 1200, 400
    roles = ["Fintech &amp; payments engineer", "USSD gateway builder",
             "TypeScript · Node · Fastify", "M-Pesa Daraja integrator",
             "Pixel-pet collector"]
    role_svg = "".join(
        f'<text class="role" style="animation-delay:{i * 3}s" x="64" y="244" '
        f'font-size="26" font-weight="600" fill="#FFFFFF" {MONO}>&gt; {r}</text>'
        for i, r in enumerate(roles))
    GW, GH, cells = portrait_cells(44)
    portrait_svg = cells_svg(cells, 6, "dark", ox=876, oy=26)
    pets = "".join(pet_group(PETS[idx], 64 + n * 92, 338, 4,
                             delay=n * 0.3, dur=1.6 + (n % 3) * 0.3)
                   for n, idx in enumerate([0, 1, 8, 12, 17, 24]))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Emmanuel Nyakoe — Software Developer">
<style>
 .tw{{animation:tw 2.6s ease-in-out infinite}} @keyframes tw{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}
 .pet{{animation:bob 1s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
 @keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
 .role{{opacity:0;animation:role 15s ease-in-out infinite}}
 @keyframes role{{0%{{opacity:0}}4%,17%{{opacity:1}}21%,100%{{opacity:0}}}}
 {PX_CSS}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="#000000" stroke="#2A2A2A" stroke-width="2"/>
{twinkles(W, H, 46, 11, xmax=840)}
<text x="64" y="72" font-size="19" letter-spacing="6" fill="#9A9A9A" {MONO}>HELLO WORLD, I'M</text>
<text x="62" y="148" font-size="66" font-weight="800" letter-spacing="1" fill="#FFFFFF" {FONT}>EMMANUEL NYAKOE</text>
<rect x="64" y="168" width="120" height="6" fill="#FFFFFF"/>
<text x="64" y="206" font-size="23" fill="#CCCCCC" {FONT}>Software Developer @ Nemtel Systems · Nakuru, Kenya</text>
{role_svg}
<g {FONT} font-size="15" font-weight="700">
 <rect x="64" y="268" width="168" height="36" fill="#FFFFFF"/><text x="148" y="291" text-anchor="middle" fill="#000000">OPEN TO WORK</text>
 <rect x="246" y="268" width="196" height="36" fill="none" stroke="#FFFFFF" stroke-width="2"/><text x="344" y="291" text-anchor="middle" fill="#FFFFFF">106+ PUBLIC REPOS</text>
 <rect x="456" y="268" width="168" height="36" fill="none" stroke="#777777" stroke-width="2"/><text x="540" y="291" text-anchor="middle" fill="#CCCCCC">FINTECH · USSD</text>
</g>
{pets}
{portrait_svg}
</svg>'''
    open(f"{ASSETS}/banner.svg", "w").write(svg)
    print("banner", len(svg))

# ---------- pets sanctuary: NO card wrap, transparent ----------
def sanctuary():
    cols = 6; rows = math.ceil(len(PETS) / cols)
    cell_w, cell_h, px = 196, 150, 9
    W = cols * cell_w + 24; H = 76 + rows * cell_h
    cells = ""
    for i, pet in enumerate(PETS):
        cx = 12 + (i % cols) * cell_w; cy = 76 + (i // cols) * cell_h
        cells += pet_group(pet, cx + (cell_w - 14 * px) // 2, cy + 8, px,
                           delay=(i % 7) * 0.28, dur=2.0 + (i % 5) * 0.35)
        cells += (f'<text x="{cx + cell_w // 2}" y="{cy + cell_h - 24}" text-anchor="middle" '
                  f'font-size="17" font-weight="600" fill="#8B949E" {FONT}>{pet[0]}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Pixel Pet Sanctuary — {len(PETS)} original kawaii pixel pets">
<style>
 .pet{{animation:bob 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
 @keyframes bob{{0%,100%{{transform:translateY(0) rotate(-1.5deg)}}50%{{transform:translateY(-9px) rotate(1.5deg)}}}}
</style>
<text x="{W // 2}" y="46" text-anchor="middle" font-size="34" font-weight="800" letter-spacing="4" fill="#8B949E" {FONT}>PIXEL PET SANCTUARY</text>
{cells}
</svg>'''
    open(f"{ASSETS}/pixel-pets.svg", "w").write(svg)
    print("sanctuary", W, H, len(svg))

# ---------- footer + divider: flat, sharp, monochrome ----------
def footer():
    W, H = 1200, 220
    pets = "".join(pet_group(PETS[idx], 196 + n * 108, 150, 4,
                             delay=n * 0.3, dur=1.8 + (n % 3) * 0.4)
                   for n, idx in enumerate([0, 1, 8, 12, 13, 17, 19, 23]))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Thanks for visiting">
<style>
 .pet{{animation:bob 2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}}
 @keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-7px)}}}}
 .tw{{animation:tw 2.6s ease-in-out infinite}} @keyframes tw{{0%,100%{{opacity:.2}}50%{{opacity:1}}}}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="#000000" stroke="#2A2A2A" stroke-width="2"/>
{twinkles(W, H, 34, 31)}
<text x="600" y="76" text-anchor="middle" font-size="38" font-weight="800" fill="#FFFFFF" {FONT}>Thanks for stopping by!</text>
<text x="600" y="112" text-anchor="middle" font-size="20" fill="#BBBBBB" {FONT}>Let's build something reliable, beautiful — and a little bit kawaii.</text>
{pets}
</svg>'''
    open(f"{ASSETS}/footer.svg", "w").write(svg)
    print("footer", len(svg))

def divider():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24" role="img" aria-label="divider">
<style>.dash{animation:move 3s linear infinite}@keyframes move{to{stroke-dashoffset:-96}}</style>
<line x1="8" y1="12" x2="1192" y2="12" stroke="#8B949E" stroke-width="3" stroke-dasharray="24 12" class="dash"/>
<rect x="593" y="5" width="14" height="14" fill="#8B949E" transform="rotate(45 600 12)"/>
<rect x="296" y="8" width="8" height="8" fill="#8B949E"/>
<rect x="896" y="8" width="8" height="8" fill="#8B949E"/>
</svg>'''
    open(f"{ASSETS}/divider.svg", "w").write(svg)
    print("divider", len(svg))

if __name__ == "__main__":
    contact_sheet(); portrait(); banner(); sanctuary(); footer(); divider()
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
