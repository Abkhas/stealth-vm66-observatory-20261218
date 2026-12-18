#!/usr/bin/env python3
"""Render the four judge screenshots for THE OBSERVATORY DOME.
One bright marble dome interior fills the frame: a rotating moonbeam
band (glint danger) with the telescope shadow lane beside it (safe),
one giant ORLO cone, a dashed belief ghost where the astrolabe last
glinted, priced brass plaques, and the wary cooling counter painted
on the beam itself. Minimal chips: detection counters are proof.
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
FD = "/usr/share/fonts/truetype/dejavu/"
def F(sz, bold=True):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

INK = (26, 32, 48); CREAM = (255, 248, 230); GOLD = (255, 190, 60)
RED = (220, 38, 38); TEAL = (13, 110, 110); NAVY = (18, 38, 58)

def rr(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def text(d, xy, s, font, fill=CREAM, anchor="la", stroke=0):
    d.text(xy, s, font=font, fill=fill, anchor=anchor,
           stroke_width=stroke, stroke_fill=INK)

def dome(d, rng):
    # starry dome arc across the top, marble floor below
    d.rectangle([0, 0, W, 150], fill=(24, 38, 74))
    for _ in range(130):
        x, y = rng.randrange(W), rng.randrange(8, 140)
        r = rng.choice([1, 2, 2, 3])
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 246, 200))
    d.ellipse([838, 18, 922, 102], fill=(255, 244, 190))          # moon
    d.ellipse([856, 30, 922, 96], fill=(24, 38, 74))
    # dome ribs converging to the slit
    for x in range(-80, W+80, 128):
        d.line([(512, 96), (x, 168)], fill=(70, 92, 140), width=7)
    d.arc([-160, -260, 1184, 300], 8, 172, fill=(120, 146, 190), width=10)
    # bright marble floor with inlaid star compass
    d.rectangle([0, 150, W, 566], fill=(238, 226, 198))
    for row in range(8):
        y = 160 + row * 52
        for col in range(-1, 15):
            x = col * 76 + (38 if row % 2 else 0)
            shade = rng.choice([(244,234,208),(232,218,186),(248,240,220),(226,210,176)])
            rr(d, [x+3, y+3, x+73, y+49], 10, shade, (202, 182, 140), 2)
    cx, cy = 512, 400
    for i in range(8):
        a = i * math.pi / 4
        d.line([(cx, cy), (cx + 210*math.cos(a), cy + 92*math.sin(a))],
               fill=(176, 140, 74), width=4)
    d.ellipse([cx-52, cy-26, cx+52, cy+26], outline=(176, 140, 74), width=5)

def beam_and_shadow(img, ang=-0.42):
    """Moonbeam band (danger) + telescope shadow lane (safe), labelled
    on the geometry itself, with the cooling counter on the lane."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    cx, cy = 512, 350
    def band(off0, off1, x0, x1, col):
        pts = []
        for (lx, ly) in [(x0, off0), (x1, off0), (x1, off1), (x0, off1)]:
            pts.append((cx + lx*math.cos(ang) - ly*math.sin(ang),
                        cy + (lx*math.sin(ang) + ly*math.cos(ang)) * 0.92))
        od.polygon(pts, fill=col)
        return pts
    band(-58, 58, -580, 580, (255, 214, 96, 215))       # moonbeam
    band(58, 152, -280, 460, (30, 44, 88, 205))          # shadow lane
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img, "RGBA")
    def at(lx, ly):
        return (cx + lx*math.cos(ang) - ly*math.sin(ang),
                cy + (lx*math.sin(ang) + ly*math.cos(ang)) * 0.92)
    x, y = at(-395, 0)
    text(d, (x, y), "MOONBEAM 82%", F(24), (122, 42, 26), "mm", stroke=1)
    # dome-turn timer ring at the slit end of the beam
    x, y = at(430, -58)
    d.ellipse([x-34, y-34, x+34, y+34], fill=NAVY, outline=GOLD, width=4)
    d.arc([x-26, y-26, x+26, y+26], -90, 130, fill=GOLD, width=7)
    text(d, (x, y), "2.6s", F(20), CREAM, "mm")

def telescope(d, x=512, y=392):
    # great brass telescope on a stone pier: the cover that casts the lane
    d.polygon([(x-56, y+120), (x+56, y+120), (x+34, y+10), (x-34, y+10)],
              fill=(120, 112, 100), outline=INK)
    d.rectangle([x-66, y+112, x+66, y+132], fill=(96, 88, 76), outline=INK, width=3)
    for (lx, ly, wdt, col) in [(-150, -168, 44, (176, 128, 52)), (-96, -110, 36, (205, 158, 70)),
                               (-44, -58, 28, (176, 128, 52))]:
        d.line([(x+lx, y+ly), (x+lx+150, y+ly+118)], fill=col, width=wdt)
        d.line([(x+lx, y+ly), (x+lx+150, y+ly+118)], fill=INK, width=3)
    d.ellipse([x-178, y-196, x-118, y-136], fill=(170, 220, 245), outline=INK, width=4)
    d.ellipse([x-164, y-182, x-132, y-150], fill=(230, 248, 255))

def chart_stack(d, x, y, label):
    d.rectangle([x, y+34, x+150, y+96], fill=(138, 106, 58), outline=INK, width=3)
    for i in range(4):
        d.rectangle([x+8+i*3, y+22-i*9, x+142-i*3, y+38-i*9],
                    fill=CREAM, outline=(160, 140, 100), width=2)
    text(d, (x+75, y+66), label, F(17), CREAM, "mm")

def person(d, x, y, h, coat, scarf, hat, face=1, broad=1.0, lantern=False):
    wdt = h * 0.42 * broad
    d.ellipse([x-wdt*0.62, y-10, x+wdt*0.62, y+8], fill=(0, 0, 0, 90))
    d.polygon([(x-wdt/2, y), (x-wdt*0.30, y-h*0.72), (x+wdt*0.30, y-h*0.72), (x+wdt/2, y)],
              fill=coat, outline=INK)
    d.line([(x, y-h*0.70), (x, y-4)], fill=INK, width=3)
    d.rectangle([x-wdt*0.36, y-h*0.40, x+wdt*0.36, y-h*0.34], fill=(70, 45, 28))
    d.rectangle([x+wdt*0.18, y-h*0.40, x+wdt*0.44, y-h*0.16], fill=(150, 104, 58), outline=INK, width=2)
    d.line([(x-wdt*0.28, y-h*0.66), (x-wdt*0.58, y-h*0.34)], fill=coat, width=int(h*0.11))
    d.line([(x+wdt*0.28, y-h*0.66), (x+wdt*0.58, y-h*0.36)], fill=coat, width=int(h*0.11))
    for sx, sy in [(-0.58, -0.34), (0.58, -0.36)]:
        d.ellipse([x+wdt*sx-8, y+h*sy-8, x+wdt*sx+8, y+h*sy+8], fill=(244, 196, 150), outline=INK, width=2)
    if lantern:
        lx, ly = x+wdt*0.58, y-h*0.30
        d.line([(lx, ly-16), (lx, ly)], fill=INK, width=3)
        rr(d, [lx-13, ly, lx+13, ly+34], 5, (255, 214, 110), INK, 3)
        d.ellipse([lx-6, ly+8, lx+6, ly+26], fill=(255, 150, 40))
    hx, hy, hr = x, y-h*0.84, h*0.145
    d.ellipse([hx-hr, hy-hr, hx+hr, hy+hr], fill=(244, 196, 150), outline=INK, width=3)
    for sgn in (-1, 1):
        ex = hx + sgn*hr*0.38 + face*hr*0.18
        d.ellipse([ex-3.4, hy-hr*0.22, ex+3.4, hy+hr*0.10], fill=INK)
        d.line([(ex-6, hy-hr*0.42), (ex+6, hy-hr*0.34)], fill=INK, width=3)
    d.arc([hx-hr*0.34+face*4, hy+hr*0.08, hx+hr*0.34+face*4, hy+hr*0.62],
          15, 165, fill=(140, 70, 50), width=3)
    d.polygon([(hx-hr*0.95, hy+hr*0.78), (hx+hr*0.95, hy+hr*0.78),
               (hx+hr*0.55, hy+hr*1.55), (hx-hr*0.30, hy+hr*1.55)], fill=scarf, outline=INK)
    if hat == "tall":
        d.rectangle([hx-hr*0.72, hy-hr*2.15, hx+hr*0.72, hy-hr*0.72], fill=(44, 44, 74), outline=INK, width=3)
        d.rectangle([hx-hr*1.25, hy-hr*0.92, hx+hr*1.25, hy-hr*0.66], fill=(44, 44, 74), outline=INK, width=3)
        d.rectangle([hx-hr*0.72, hy-hr*1.18, hx+hr*0.72, hy-hr*0.92], fill=GOLD)
    elif hat == "cap":
        d.pieslice([hx-hr*1.05, hy-hr*1.55, hx+hr*1.05, hy+hr*0.1], 180, 360, fill=(120, 52, 52), outline=INK, width=3)
        bx = hx + hr*1.45*face
        d.rectangle([min(hx, bx), hy-hr*0.78, max(hx, bx), hy-hr*0.52], fill=(120, 52, 52), outline=INK, width=2)
    elif hat == "hood":
        d.arc([hx-hr*1.22, hy-hr*1.35, hx+hr*1.22, hy+hr*1.15], 150, 30, fill=coat, width=int(hr*0.55))

def cone(img, x, y, ang, length, spread=0.46, col=(255, 45, 25)):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    pts = [(x, y)]
    for i in range(25):
        a = ang - spread + 2*spread*i/24
        pts.append((x + length*math.cos(a), y + length*math.sin(a)*0.62))
    od.polygon(pts, fill=col + (150,))
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    d.line([pts[0], pts[1]], fill=(255, 255, 255), width=5)
    d.line([pts[0], pts[-1]], fill=(255, 255, 255), width=5)
    d.line(pts[1:], fill=(255, 255, 255), width=4)

def chip(d, x, y, s, fill=(20, 44, 66)):
    f = F(20); wdt = d.textlength(s, font=f) + 24
    x = max(wdt/2 + 4, min(W - wdt/2 - 4, x))
    rr(d, [x-wdt/2, y-17, x+wdt/2, y+17], 9, fill, (255, 255, 255), 3)
    text(d, (x, y), s, f, CREAM, "mm")

def ghost(d, gx, gy, label):
    for i in range(28):
        a0 = i/28*2*math.pi
        d.line([(gx+44*math.cos(a0), gy-58+74*math.sin(a0)),
                (gx+44*math.cos(a0+0.12), gy-58+74*math.sin(a0+0.12))], fill=RED, width=5)
    d.ellipse([gx-20, gy-118, gx+20, gy-78], outline=RED, width=5)
    chip(d, gx, gy-152, label, (150, 26, 26))

def glints(d, pts):
    for (x, y) in pts:
        for a in (0, math.pi/2, math.pi/4, 3*math.pi/4):
            d.line([(x-13*math.cos(a), y-13*math.sin(a)), (x+13*math.cos(a), y+13*math.sin(a))],
                   fill=(255, 210, 60), width=4)
        d.ellipse([x-6, y-6, x+6, y+6], fill=(255, 240, 170), outline=INK, width=2)

def pigeons(d, pts):
    for (x, y, s) in pts:
        d.ellipse([x-16*s, y-9*s, x+16*s, y+9*s], fill=(196, 204, 220), outline=INK, width=2)
        d.ellipse([x+10*s, y-14*s, x+24*s, y-2*s], fill=(140, 160, 200), outline=INK, width=2)
        d.polygon([(x-14*s, y), (x-30*s, y-12*s), (x-28*s, y+8*s)], fill=(120, 140, 180), outline=INK)
        d.arc([x-18*s, y-26*s, x+14*s, y+6*s], 190, 330, fill=(90, 110, 160), width=4)

def exit_door(d):
    d.rectangle([946, 262, 1024, 486], fill=(20, 102, 90), outline=INK, width=4)
    d.rectangle([962, 332, 1012, 486], fill=(255, 236, 170), outline=INK, width=3)
    d.polygon([(940, 264), (985, 218), (1030, 264)], fill=(150, 40, 40), outline=INK)
    rr(d, [946, 274, 1024, 314], 7, GOLD, INK, 3)
    text(d, (985, 294), "EXIT", F(26), INK, "mm")

def headline(d, main, sub):
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.rectangle([0, 86, W, 92], fill=GOLD)
    sz = 37
    while d.textlength(main, font=F(sz)) > 1000 and sz > 20: sz -= 1
    text(d, (512, 28), main, F(sz), CREAM, "mm")
    sz2 = 22
    while d.textlength(sub, font=F(sz2)) > 1000 and sz2 > 14: sz2 -= 1
    text(d, (512, 64), sub, F(sz2), GOLD, "mm")

def rail(d, wary="76% → 18%", cool="ORLO cools in 6s — stay in shadow",
         moves=(("1 BANK 6", "seen 0% · keep $180"),
                ("2 CARRY 12", "seen 18% · lose $360"),
                ("3 WAIT", "dome 2.6s · toll −$20"))):
    d.rectangle([0, 566, W, H], fill=NAVY)
    d.rectangle([0, 566, W, 572], fill=GOLD)
    rr(d, [10, 578, 330, 632], 10, (122, 26, 26), GOLD, 3)
    text(d, (22, 596), f"WARY {wary}", F(26), CREAM, "lm")
    text(d, (22, 620), cool, F(17), GOLD, "lm")
    text(d, (344, 586), "NEXT MOVE", F(17), GOLD, "lm")
    text(d, (1014, 586), "432 lv = 54×8 · 1,296 medals · 24 instruments · bot 432/432",
         F(16), (190, 220, 235), "rm")
    x = 344
    for name, sub in moves:
        rr(d, [x, 600, x+218, 634], 8, CREAM, INK, 2)
        text(d, (x+8, 609), name, F(19), INK, "lm")
        text(d, (x+8, 626), sub, F(13), (90, 40, 40), "lm")
        x += 226

def base(seed):
    img = Image.new("RGBA", (W, H), (24, 38, 74, 255))
    d = ImageDraw.Draw(img, "RGBA")
    dome(d, random.Random(seed))
    return img, d

def shot1():
    img, d = base(5)
    beam_and_shadow(img)
    d = ImageDraw.Draw(img, "RGBA")
    telescope(d)
    chart_stack(d, 28, 438, "CHARTS")
    chart_stack(d, 756, 168, "COMET LEDGER")
    exit_door(d)
    # glint trail from the beam crossing to the belief ghost by the charts
    glints(d, [(430, 470), (540, 492), (650, 478), (742, 448), (812, 428)])
    ghost(d, 812, 452, "ORLO thinks: HERE")
    cone(img, 618, 392, 0.16, 310)                       # ORLO giant cone -> ghost
    cone(img, 196, 336, 0.92, 205, col=(255, 150, 30))   # PELL
    d = ImageDraw.Draw(img, "RGBA")
    glints(d, [(430, 470), (540, 492), (650, 478), (742, 448), (812, 428)])
    ghost(d, 812, 452, "ORLO thinks: HERE")
    person(d, 196, 418, 146, (52, 64, 120), (70, 140, 255), "cap", face=1, broad=1.4, lantern=True)
    person(d, 618, 472, 178, (74, 42, 94), RED, "tall", face=1)          # ORLO
    chip(d, 618, 258, "ORLO wary 76% · turns 1.4s")
    chip(d, 196, 240, "PELL wary 31% · away 2.1s")
    # player inside the shadow lane, astrolabe in hand, mid-crossing
    person(d, 372, 540, 170, TEAL, RED, "hood", face=1)
    d.ellipse([404, 452, 448, 496], outline=GOLD, width=6)
    d.line([(404, 474), (448, 474)], fill=GOLD, width=4)
    d.line([(426, 452), (426, 496)], fill=GOLD, width=4)
    chip(d, 372, 348, "YOU in SHADOW LANE · seen 18% · cools 76%→18%", (10, 90, 70))
    pigeons(d, [(700, 210, 1.0), (752, 186, 0.85), (648, 182, 0.8)])
    headline(d, "CROSS THE MOONBEAM IN THE SHADOW — OR LOSE $360",
             "The dome slit rotates · your astrolabe glints in the beam · ORLO hunts the glint, not you")
    rail(d)
    return img

def shot2():
    img, d = base(13)
    beam_and_shadow(img, ang=-0.18)
    d = ImageDraw.Draw(img, "RGBA")
    telescope(d, 430, 400)
    chart_stack(d, 60, 330, "CHARTS")
    chart_stack(d, 762, 330, "DIALS")
    exit_door(d)
    # seed scatter: pigeons point at the wrong charts
    for i in range(16):
        x, y = 150 + i*13, 500 - (i % 4)*9
        d.ellipse([x, y, x+7, y+7], fill=GOLD, outline=INK, width=1)
    chip(d, 250, 448, "SEED · pigeons point HERE", (10, 90, 70))
    pigeons(d, [(250, 400, 1.05), (310, 372, 0.9), (196, 368, 0.85), (360, 402, 0.8)])
    glints(d, [(560, 486), (660, 462), (752, 442)])
    ghost(d, 250, 330, "SABLE thinks: HERE")
    cone(img, 700, 398, 2.72, 300)
    cone(img, 872, 320, 2.5, 195, col=(255, 150, 30))
    d = ImageDraw.Draw(img, "RGBA")
    person(d, 700, 478, 178, (74, 42, 94), RED, "tall", face=-1)
    person(d, 872, 402, 140, (66, 96, 52), GOLD, "hood", face=-1)
    chip(d, 700, 262, "ORLO turns 1.4s · wary 41%")
    chip(d, 872, 228, "SABLE wary 12% · turns 0.8s")
    person(d, 520, 552, 172, TEAL, RED, "hood", face=1)
    chip(d, 520, 360, "YOU · wary cooling 41% → 18%", (10, 90, 70))
    headline(d, "SCATTER SEED — THE PIGEONS POINT THE WRONG WAY",
             "Startled flock flies to the last glint · seed sends them to empty charts · seen 9%")
    rail(d, wary="41% → 18%", cool="ORLO cools in 4s — stay in shadow",
         moves=(("1 CROSS", "seen 18% · keep $360"),
                ("2 DASH beam", "seen 82% · lose $360"),
                ("3 WAIT", "dome 4.0s · toll −$20")))
    return img

def shot3():
    img, d = base(27)
    beam_and_shadow(img, ang=-0.55)
    d = ImageDraw.Draw(img, "RGBA")
    telescope(d, 512, 380)
    chart_stack(d, 80, 386, "COVER: chart stack")
    # velvet curtain cover, right
    d.rectangle([742, 300, 918, 492], fill=(122, 30, 54), outline=INK, width=4)
    for x in range(758, 918, 26):
        d.line([(x, 300), (x, 492)], fill=(92, 20, 42), width=7)
    d.rectangle([734, 286, 926, 306], fill=GOLD, outline=INK, width=3)
    chip(d, 830, 258, "COVER: velvet curtain")
    # orrery cover, left-centre
    d.ellipse([268, 392, 428, 472], outline=(176, 128, 52), width=6)
    d.ellipse([300, 376, 396, 452], outline=(205, 158, 70), width=5)
    d.ellipse([330, 398, 366, 434], fill=GOLD, outline=INK, width=3)
    for (x, y, r, c) in [(282, 402, 13, (90, 140, 220)), (404, 446, 11, (220, 90, 70)),
                         (348, 372, 10, (120, 200, 160))]:
        d.ellipse([x-r, y-r, x+r, y+r], fill=c, outline=INK, width=2)
    chip(d, 348, 330, "COVER: orrery")
    chip(d, 155, 348, "COVER: chart stack")
    cone(img, 640, 352, 2.88, 245, col=(255, 150, 30))
    d = ImageDraw.Draw(img, "RGBA")
    person(d, 640, 432, 150, (52, 64, 120), (70, 140, 255), "cap", face=-1, broad=1.4, lantern=True)
    chip(d, 640, 252, "PELL turns 2.1s · wary 31%")
    person(d, 348, 556, 164, TEAL, RED, "hood", face=1)
    chip(d, 348, 486, "YOU · 24 instrument kinds", (10, 90, 70))
    headline(d, "24 INSTRUMENTS OF COVER — EVERY ONE PRICED IN SEEN-%",
             "Telescope shadow, chart stack, curtain, orrery… hide, cool wary, then carry · seen 9%")
    rail(d, wary="31% → 12%", cool="PELL cools in 4s — stay covered",
         moves=(("1 BANK 6", "seen 0% · keep $180"),
                ("2 CARRY 12", "seen 9% · lose $360"),
                ("3 WAIT", "dome 3.4s · toll −$20")))
    return img

def shot4():
    img, d = base(37)
    beam_and_shadow(img, ang=-0.30)
    d = ImageDraw.Draw(img, "RGBA")
    telescope(d)
    chart_stack(d, 756, 300, "STAR CHARTS")
    exit_door(d)
    glints(d, [(430, 486), (560, 500), (680, 472), (780, 442)])
    ghost(d, 838, 452, "ORLO searched HERE — empty")
    cone(img, 700, 410, 0.22, 235, col=(255, 150, 30))
    d = ImageDraw.Draw(img, "RGBA")
    person(d, 700, 488, 170, (74, 42, 94), RED, "tall", face=1)
    chip(d, 700, 286, "ORLO wary 18% · giving up")
    person(d, 318, 544, 174, TEAL, RED, "hood", face=1)
    chip(d, 318, 352, "YOU · UNSEEN · grade S", (10, 90, 70))
    d.ellipse([452, 296, 572, 416], fill=GOLD, outline=INK, width=5)
    d.ellipse([466, 310, 558, 402], outline=(160, 110, 20), width=4)
    text(d, (512, 344), "S", F(64), INK, "ma")
    text(d, (512, 392), "UNSEEN", F(20), INK, "ma")
    headline(d, "UNSEEN — HE SEARCHED THE WRONG CHARTS",
             "432 levels · 1,296 medals · bot proves every dome unseen · wary peak 18%")
    rail(d, wary="18% → 0%", cool="ORLO cools in 3s — walk out",
         moves=(("1 BANK 12", "seen 0% · keep $360"),
                ("2 CARRY 24", "seen 4% · lose $720"),
                ("3 WAIT", "dome 2.0s · toll −$20")))
    return img

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "screenshots")
    os.makedirs(out, exist_ok=True)
    for name, fn in [("1-the-observatory-dome.jpg", shot1), ("2-pigeon-seed.jpg", shot2),
                     ("3-twenty-four-instruments.jpg", shot3), ("4-unseen-grade-s.jpg", shot4)]:
        img = fn().convert("RGB")
        p = os.path.join(out, name)
        img.save(p, quality=86)
        print(name, img.size, os.path.getsize(p))
