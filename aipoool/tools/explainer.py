"""AIPOOOL knowledge explainer videos: animated diagrams, charts and flowcharts with a synced female voiceover.

Usage:  ELEVENLABS_API_KEY=... python3 explainer.py <spec.py> <out_dir>

spec.py defines EXPLAINERS = [ {
    "id": "k1203", "when": "2026-12-03T08:30:00", "tag": "AI BASICS",
    "title": "How does an AI\nagent decide?",          # 2 lines, <= 20 chars each
    "style": "glass",                                   # optional; default rotates by date
    "scenes": [                                         # 5-8 scenes; each "say" is one spoken sentence or two
        {"say": "...", "type": "title", "sub": "optional subtitle"},
        {"say": "...", "type": "flow", "heading": "...", "nodes": [["Goal", "what you want"], ["Plan", ""], ...]},
        ...
        {"say": "...", "type": "takeaway", "text": "One line to remember", "highlight": "word"},
    ],
    "body": "LinkedIn caption body", "tags": "#AIExplained #..."
} ]

Scene types and their data (all text short; the renderer wraps and shrinks):
  title     sub
  flow      heading, nodes [[label, sub], ...] 2-6       (step-by-step process, arrows drawn in order)
  cycle     heading, nodes [[label, sub], ...] 3-6, center  (loop that repeats)
  hub       heading, center, nodes [[label, sub], ...] 3-6 (one thing connected to many)
  stack     heading, layers [[label, sub], ...] 2-5 bottom->top (layers / tech stack)
  bars      heading, items [[label, value], ...] 2-6, unit, note (bar chart, values numeric)
  stats     heading, items [[big, label], ...] 2-4       (big numbers or short words)
  compare   heading, left {title, points[]}, right {title, points[]}  (A vs B)
  list      heading, items [str, ...] 3-6                (numbered list)
  timeline  heading, items [[when, label], ...] 3-6
  pipeline  heading, inputs [str..] 1-3, core, outputs [str..] 1-3 (input -> model -> output)
  funnel    heading, items [str, ...] 3-5                (narrowing stages)
  takeaway  text, highlight (a word or phrase inside text)
Optional on any scene: "source" (small credit line), "note" (small caption under the diagram).
"""
import os, sys, math, random, subprocess, importlib.util, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import numpy as np
import make_posts as M

W = H = 1080
FPS = 30
VOICE_ID = "XrExE9yKIg1WjnnlVkGX"  # Matilda - Knowledgable, Professional (female, natural)
IN = "/usr/share/fonts/opentype/inter/"
GF = "/usr/share/fonts/truetype/google-fonts/"
LIB = "/usr/share/fonts/truetype/liberation/"
DJ = "/usr/share/fonts/truetype/dejavu/"

FONTSETS = {
    "poppins": {"head": GF + "Poppins-Bold.ttf", "bold": GF + "Poppins-Bold.ttf", "body": GF + "Poppins-Medium.ttf",
                "light": GF + "Poppins-Regular.ttf", "mono": DJ + "DejaVuSansMono.ttf", "accent": GF + "Poppins-MediumItalic.ttf"},
    "editorial": {"head": IN + "InterDisplay-Black.otf", "bold": IN + "Inter-Bold.otf", "body": IN + "Inter-Medium.otf",
                  "light": IN + "Inter-Regular.otf", "mono": DJ + "DejaVuSansMono.ttf", "accent": GF + "Lora-Italic-Variable.ttf"},
    "inter": {"head": IN + "InterDisplay-ExtraBold.otf", "bold": IN + "Inter-SemiBold.otf", "body": IN + "Inter-Medium.otf",
              "light": IN + "Inter-Regular.otf", "mono": DJ + "DejaVuSansMono.ttf", "accent": IN + "InterDisplay-Medium.otf"},
    "mono": {"head": LIB + "LiberationMono-Bold.ttf", "bold": LIB + "LiberationMono-Bold.ttf", "body": LIB + "LiberationMono-Regular.ttf",
             "light": LIB + "LiberationMono-Regular.ttf", "mono": LIB + "LiberationMono-Regular.ttf", "accent": LIB + "LiberationMono-Italic.ttf"},
    "condensed": {"head": DJ + "DejaVuSansCondensed-Bold.ttf", "bold": DJ + "DejaVuSansCondensed-Bold.ttf",
                  "body": IN + "Inter-Medium.otf", "light": IN + "Inter-Regular.otf", "mono": DJ + "DejaVuSansMono.ttf",
                  "accent": DJ + "DejaVuSerifCondensed-BoldItalic.ttf"},
}

# Presentation styles. Each video uses a different one (rotates by date unless "style" is set).
STYLES = {
    "neon": dict(bg=(4, 4, 8), glow=[((40, 70, 10), (-300, -300, 500, 500)), ((60, 10, 40), (640, 640, 1400, 1400))],
                 text=(240, 242, 248), muted=(140, 146, 168), card=(16, 16, 26), edge=(48, 50, 72),
                 acc=[(163, 230, 53), (236, 72, 153), (34, 211, 238), (167, 139, 250), (250, 204, 21)],
                 fonts="poppins", align="center", radius=26, node="pill", line="glow", label="pill", progress="bar",
                 deco="particles"),
    "blueprint": dict(bg=(6, 16, 36), glow=[((10, 40, 80), (500, -300, 1400, 500))],
                      text=(226, 236, 250), muted=(120, 146, 186), card=(10, 26, 54), edge=(70, 120, 190),
                      acc=[(96, 200, 255), (255, 255, 255), (255, 196, 80), (120, 230, 200), (255, 140, 120)],
                      fonts="mono", align="left", radius=4, node="box", line="dashed", label="bracket", progress="ticks",
                      deco="crosshair"),
    "editorial": dict(bg=(12, 10, 9), glow=[((22, 16, 12), "beam"), ((30, 8, 2), (-350, 700, 450, 1500))],
                      text=(245, 235, 221), muted=(160, 148, 136), card=(28, 24, 22), edge=(70, 62, 56),
                      acc=[(255, 107, 74), (150, 214, 170), (240, 190, 80), (140, 170, 255), (200, 160, 255)],
                      fonts="editorial", align="left", radius=18, node="card", line="thin", label="chapter", progress="line",
                      deco="dust"),
    "glass": dict(bg=(10, 8, 28), glow=[((60, 30, 120), (-200, -200, 700, 700)), ((10, 60, 110), (500, 500, 1300, 1300))],
                  text=(244, 244, 255), muted=(170, 168, 205), card=(255, 255, 255), edge=(255, 255, 255),
                  acc=[(129, 140, 248), (244, 114, 182), (45, 212, 191), (251, 191, 36), (96, 165, 250)],
                  fonts="inter", align="center", radius=34, node="glass", line="soft", label="pill", progress="dots",
                  deco="orbs"),
    "terminal": dict(bg=(3, 7, 4), glow=[((8, 30, 12), (200, 200, 900, 900))],
                     text=(200, 255, 210), muted=(90, 150, 110), card=(8, 20, 12), edge=(40, 110, 60),
                     acc=[(74, 222, 128), (250, 204, 21), (56, 189, 248), (244, 114, 182), (255, 255, 255)],
                     fonts="mono", align="left", radius=0, node="bracket", line="ascii", label="prompt", progress="ascii",
                     deco="scan"),
    "bold": dict(bg=(10, 10, 12), glow=[],
                 text=(250, 250, 250), muted=(150, 150, 160), card=(24, 24, 28), edge=(60, 60, 70),
                 acc=[(255, 214, 10), (59, 130, 246), (255, 69, 58), (48, 209, 88), (191, 90, 242)],
                 fonts="condensed", align="left", radius=0, node="block", line="thick", label="block", progress="bar",
                 deco="stripes"),
    "aurora": dict(bg=(3, 14, 18), glow=[((10, 70, 70), (-200, 300, 600, 1100)), ((40, 20, 80), (500, -200, 1300, 600))],
                   text=(236, 252, 250), muted=(130, 170, 170), card=(14, 34, 40), edge=(40, 90, 96),
                   acc=[(45, 212, 191), (192, 132, 252), (251, 146, 60), (125, 211, 252), (250, 204, 21)],
                   fonts="poppins", align="center", radius=40, node="pill", line="curve", label="underline", progress="line",
                   deco="aurora"),
}
STYLE_ORDER = ["glass", "blueprint", "neon", "editorial", "terminal", "aurora", "bold"]


def pick_style(p):
    if p.get("style") in STYLES:
        return p["style"]
    d = datetime.date.fromisoformat(p["when"][:10])
    return STYLE_ORDER[d.toordinal() % len(STYLE_ORDER)]


# ---------------- helpers ----------------
def cl(x): return max(0.0, min(1.0, x))
def ease(x): x = cl(x); return x * x * (3 - 2 * x)
def pr(u, a, b): return ease((u - a) / max(1e-6, b - a))
def mix(c1, c2, k): return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))
def rgba(c, a): return tuple(c[:3]) + (int(255 * cl(a)),)


class Ctx:
    def __init__(self, st):
        self.st = st
        self.S = STYLES[st]
        self.fs = FONTSETS[self.S["fonts"]]
        self._fc = {}

    def F(self, kind, size):
        k = (kind, int(size))
        if k not in self._fc:
            f = ImageFont.truetype(self.fs[kind], int(size))
            if "Lora" in self.fs[kind]:
                try: f.set_variation_by_axes([600])
                except Exception: pass
            self._fc[k] = f
        return self._fc[k]


def make_bg(S):
    img = Image.new("RGB", (W, H), S["bg"])
    if S["glow"]:
        glow = Image.new("RGB", (W, H), (0, 0, 0))
        g = ImageDraw.Draw(glow)
        for c, box in S["glow"]:
            if box == "beam":
                g.polygon([(700, -100), (1250, -100), (380, 1200), (-170, 1200)], fill=c)
            else:
                g.ellipse(box, fill=c)
        glow = glow.filter(ImageFilter.GaussianBlur(150))
        img = Image.fromarray(np.clip(np.asarray(img, dtype="int16") + np.asarray(glow, dtype="int16"), 0, 255).astype("uint8"))
    return img


class Pen:
    """Drawing helpers bound to one frame (alpha-aware text, wrapping, style-aware shapes)."""

    def __init__(self, ctx, img):
        self.c, self.S, self.img = ctx, ctx.S, img
        self.d = ImageDraw.Draw(img, "RGBA")

    def text(self, xy, s, kind, size, color, a, anchor="mm"):
        if a <= 0.01 or not s:
            return
        f = self.c.F(kind, size)
        if a >= 0.99:
            self.d.text(xy, s, font=f, fill=tuple(color[:3]), anchor=anchor)
            return
        bb = self.d.textbbox(xy, s, font=f, anchor=anchor)
        mw, mh = int(bb[2] - bb[0]) + 8, int(bb[3] - bb[1]) + 8
        mask = Image.new("L", (mw, mh), 0)
        ImageDraw.Draw(mask).text((xy[0] - bb[0] + 4, xy[1] - bb[1] + 4), s, font=f, fill=int(255 * a), anchor=anchor)
        self.img.paste(Image.new("RGB", (mw, mh), tuple(color[:3])), (int(bb[0]) - 4, int(bb[1]) - 4), mask)

    def width(self, s, kind, size):
        return self.d.textlength(s, font=self.c.F(kind, size))

    def fit(self, s, kind, size, maxw, minsize=18):
        while size > minsize and self.width(s, kind, size) > maxw:
            size -= 2
        return size

    def wrap(self, s, kind, size, maxw, maxlines=3, minsize=18):
        """Return (lines, size) so that text fits in maxw with at most maxlines lines."""
        parts = s.split("\n")
        while True:
            lines = []
            for part in parts:
                words, cur = part.split(), ""
                for w_ in words:
                    t = (cur + " " + w_).strip()
                    if self.width(t, kind, size) <= maxw or not cur:
                        cur = t
                    else:
                        lines.append(cur); cur = w_
                lines.append(cur)
            if (len(lines) <= maxlines and all(self.width(l, kind, size) <= maxw for l in lines)) or size <= minsize:
                return lines, size
            size -= 2

    def block(self, cx, cy, s, kind, size, color, a, maxw, maxlines=3, anchor_x="m", lh=1.18):
        lines, sz = self.wrap(s, kind, size, maxw, maxlines)
        total = len(lines) * sz * lh
        y = cy - total / 2 + sz * lh / 2
        for l in lines:
            self.text((cx, y), l, kind, sz, color, a, anchor=anchor_x + "m")
            y += sz * lh
        return total

    def rr(self, box, fill=None, outline=None, width=2, r=None):
        r = self.S["radius"] if r is None else r
        x0, y0, x1, y1 = box
        if x1 <= x0 or y1 <= y0:
            return
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        self.d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

    def node(self, box, color, a, active=1.0):
        """Style-specific node/card."""
        S, kind = self.S, self.S["node"]
        if a <= 0.01:
            return
        x0, y0, x1, y1 = box
        if kind == "glass":
            self.rr(box, fill=rgba((255, 255, 255), 0.07 * a + 0.05 * active * a), outline=rgba(color, (0.35 + 0.5 * active) * a), width=2)
            self.d.line((x0 + 30, y0 + 1, x1 - 30, y0 + 1), fill=rgba((255, 255, 255), 0.35 * a), width=2)
        elif kind == "box":
            self.rr(box, fill=rgba(S["card"], a), outline=rgba(color, a), width=2)
            for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
                self.d.rectangle((cx - 4, cy - 4, cx + 4, cy + 4), fill=rgba(color, a))
        elif kind == "bracket":
            self.d.rectangle(box, fill=rgba(S["card"], 0.8 * a))
            L = 22
            for (cx, cy, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
                self.d.line((cx, cy, cx + dx * L, cy), fill=rgba(color, a), width=3)
                self.d.line((cx, cy, cx, cy + dy * L), fill=rgba(color, a), width=3)
        elif kind == "block":
            self.d.rectangle((x0 + 8, y0 + 8, x1 + 8, y1 + 8), fill=rgba(mix(S["bg"], color, .35), a))
            self.d.rectangle(box, fill=rgba(mix(S["card"], color, .18 + .2 * active), a), outline=rgba(color, a), width=3)
        elif kind == "card":
            self.rr(box, fill=rgba(mix(S["card"], color, .10 * active), a), outline=rgba(mix(S["edge"], color, active), a), width=2)
        else:  # pill
            rad = min((y1 - y0) / 2, 46)
            self.rr(box, fill=rgba(mix(S["card"], color, .28 * active), a), outline=rgba(color, a), width=3, r=rad)
            if S["line"] == "glow" and active > .5:
                for g in range(3, 0, -1):
                    self.rr((x0 - g * 5, y0 - g * 5, x1 + g * 5, y1 + g * 5), outline=rgba(color, a * .12 * g), width=2,
                            r=rad + g * 5)

    def connector(self, p, q, color, a, k=1.0, u=0.0):
        """Arrow from p to q, drawn up to fraction k, in the style's line language."""
        if a <= 0.01 or k <= 0:
            return
        S = self.S
        x0, y0 = p; x1, y1 = q
        xe, ye = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        style = S["line"]
        col = rgba(color, a)
        if style == "dashed":
            n = int(math.hypot(xe - x0, ye - y0) / 14)
            for i in range(0, n, 2):
                t0, t1 = i / max(1, n), (i + 1) / max(1, n)
                self.d.line((x0 + (xe - x0) * t0, y0 + (ye - y0) * t0, x0 + (xe - x0) * t1, y0 + (ye - y0) * t1), fill=col, width=3)
        elif style == "ascii":
            n = int(math.hypot(xe - x0, ye - y0) / 18)
            for i in range(n):
                t = i / max(1, n)
                self.d.ellipse((x0 + (xe - x0) * t - 2, y0 + (ye - y0) * t - 2, x0 + (xe - x0) * t + 2, y0 + (ye - y0) * t + 2), fill=col)
        else:
            wdt = {"thick": 8, "glow": 4, "thin": 2, "soft": 3, "curve": 4}.get(style, 3)
            if style == "glow":
                self.d.line((x0, y0, xe, ye), fill=rgba(color, a * .25), width=12)
            self.d.line((x0, y0, xe, ye), fill=col, width=wdt)
        if k >= 0.98:
            ang = math.atan2(y1 - y0, x1 - x0)
            L = 20 if style != "thick" else 28
            pts = [(x1, y1), (x1 - L * math.cos(ang - .45), y1 - L * math.sin(ang - .45)),
                   (x1 - L * math.cos(ang + .45), y1 - L * math.sin(ang + .45))]
            self.d.polygon(pts, fill=col)
        # travelling pulse
        if k >= 1 and style in ("glow", "soft", "curve", "thin"):
            ph = (u * 0.8) % 1
            px, py = x0 + (x1 - x0) * ph, y0 + (y1 - y0) * ph
            self.d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=rgba(color, a))


# ---------------- frame chrome ----------------
def chrome(pen, t, END, si, heading, a, tag):
    S = pen.S
    M.B.logo(pen.img, 60, 52, w=200)
    if heading:
        lab = S["label"]
        acc = S["acc"][0]
        x = W - 60
        if lab == "pill":
            f = pen.c.F("bold", 22); tw = pen.width(tag, "bold", 22)
            pen.rr((x - tw - 36, 60, x, 100), fill=rgba(mix(S["bg"], acc, .2), a), outline=rgba(acc, a), width=2, r=20)
            pen.text((x - 18, 80), tag, "bold", 22, acc, a, "rm")
        elif lab == "bracket":
            pen.text((x, 80), f"[ {tag} ]", "bold", 22, acc, a, "rm")
        elif lab == "prompt":
            pen.text((x, 80), f"$ {tag.lower().replace(' ', '_')}", "bold", 22, acc, a, "rm")
        elif lab == "block":
            tw = pen.width(tag, "bold", 24)
            pen.d.rectangle((x - tw - 30, 58, x, 102), fill=rgba(acc, a))
            pen.text((x - 15, 80), tag, "bold", 24, S["bg"], a, "rm")
        elif lab == "underline":
            pen.text((x, 76), tag, "bold", 22, acc, a, "rm")
            tw = pen.width(tag, "bold", 22)
            pen.d.line((x - tw, 96, x, 96), fill=rgba(acc, a), width=3)
        else:  # chapter
            pen.text((x, 80), f"{si:02d} / {tag}", "accent", 28, acc, a, "rm")
    # progress
    p = t / END
    acc = S["acc"][0]
    kind = S["progress"]
    if kind == "bar":
        pen.d.rectangle((0, H - 8, int(W * p), H), fill=rgba(acc, 1))
    elif kind == "line":
        px = int(90 + (W - 180) * p)
        pen.d.line((90, H - 40, W - 90, H - 40), fill=rgba(S["edge"], 1), width=2)
        pen.d.line((90, H - 40, px, H - 40), fill=rgba(acc, 1), width=3)
        pen.d.ellipse((px - 6, H - 46, px + 6, H - 34), fill=rgba(acc, 1))
    elif kind == "dots":
        n = 12
        for i in range(n):
            on = i / n <= p
            pen.d.ellipse((W / 2 - n * 14 + i * 28 - 5, H - 45, W / 2 - n * 14 + i * 28 + 5, H - 35),
                          fill=rgba(acc if on else S["edge"], 1 if on else .35))
    elif kind == "ticks":
        for i in range(41):
            x = 90 + i * (W - 180) / 40
            hh = 14 if i % 5 == 0 else 7
            pen.d.line((x, H - 40, x, H - 40 - hh), fill=rgba(acc if i / 40 <= p else S["edge"], 1), width=2)
    elif kind == "ascii":
        n = 30
        k = int(n * p)
        pen.text((90, H - 40), "[" + "#" * k + "." * (n - k) + f"] {int(p * 100):3d}%", "mono", 22, acc, 1, "lm")


def deco(pen, t):
    S, d = pen.S, pen.d
    kind = S["deco"]
    random.seed(7)
    if kind in ("particles", "dust"):
        n = 50 if kind == "particles" else 28
        for _ in range(n):
            x, y = random.uniform(0, W), random.uniform(0, H)
            vx, vy = random.uniform(-10, 10), random.uniform(-16, -3)
            c = random.choice(S["acc"]) if kind == "particles" else (245, 225, 200)
            r = random.uniform(1.2, 3.0) if kind == "particles" else random.uniform(1, 2)
            px, py = (x + vx * t) % W, (y + vy * t) % H
            tw = .3 + .3 * math.sin(t * 2 + x)
            d.ellipse((px - r, py - r, px + r, py + r), fill=rgba(c, tw))
    elif kind == "crosshair":
        for (x, y) in ((90, 150), (990, 150), (90, 1010), (990, 1010)):
            d.line((x - 14, y, x + 14, y), fill=rgba(S["edge"], .7), width=2)
            d.line((x, y - 14, x, y + 14), fill=rgba(S["edge"], .7), width=2)
    elif kind == "orbs":
        for i in range(3):
            cx = W / 2 + math.cos(t * .25 + i * 2.1) * 380
            cy = H / 2 + math.sin(t * .2 + i * 2.1) * 380
            c = S["acc"][i]
            for g in range(5, 0, -1):
                r = 40 + g * 18
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=rgba(c, .018 * g))
    elif kind == "scan":
        y = (t * 120) % H
        d.rectangle((0, y, W, y + 3), fill=rgba(S["acc"][0], .08))
    elif kind == "aurora":
        for i in range(2):
            pts = []
            for x in range(0, W + 40, 40):
                y = 200 + i * 640 + math.sin(x / 160 + t * .6 + i) * 60
                pts.append((x, y))
            d.line(pts, fill=rgba(S["acc"][i], .10), width=50)
    elif kind == "stripes":
        for i in range(6):
            x = W - 60 - i * 22
            d.line((x, 990, x - 40, 1030), fill=rgba(S["acc"][0], .5), width=6)


# ---------------- scenes ----------------
def heading_y(pen):
    return 185


def draw_heading(pen, text, u, a):
    if not text:
        return 0
    S = pen.S
    k = pr(u, 0, .5)
    if S["align"] == "left":
        lines, sz = pen.wrap(text, "head", 56, 900, 2)
        y = 185
        for l in lines:
            pen.text((90 + (1 - k) * 30, y), l, "head", sz, S["text"], a * k, "lm")
            y += sz * 1.12
        return y - 185
    lines, sz = pen.wrap(text, "head", 56, 940, 2)
    y = 185
    for l in lines:
        pen.text((W / 2, y + (1 - k) * 20), l, "head", sz, S["text"], a * k, "mm")
        y += sz * 1.12
    return y - 185


def reveal_times(n, dur, start=0.5, end_frac=0.78):
    end = max(start + 0.5, dur * end_frac)
    return [start + (end - start) * i / max(1, n) for i in range(n)]


def sc_title(pen, sc, u, dur, a, p):
    S = pen.S
    acc, acc2 = S["acc"][0], S["acc"][1]
    l1, l2 = (p["title"].split("\n") + [""])[:2]
    left = S["align"] == "left"
    x = 90 if left else W / 2
    anc = "l" if left else "m"
    sz = min(pen.fit(l1, "head", 100, 900), pen.fit(l2, "head", 100, 900))
    tagk = pr(u, 0, .4)
    tw = pen.width(p["tag"], "bold", 26)
    if left:
        pen.rr((90, 300, 90 + tw + 40, 346), fill=rgba(mix(S["bg"], acc, .25), a * tagk), outline=rgba(acc, a * tagk), width=2, r=23)
        pen.text((110, 323), p["tag"], "bold", 26, acc, a * tagk, "lm")
    else:
        pen.rr((W / 2 - tw / 2 - 20, 300, W / 2 + tw / 2 + 20, 346), fill=rgba(mix(S["bg"], acc, .25), a * tagk),
               outline=rgba(acc, a * tagk), width=2, r=23)
        pen.text((W / 2, 323), p["tag"], "bold", 26, acc, a * tagk, "mm")
    k1, k2 = pr(u, .2, .8), pr(u, .45, 1.05)
    pen.text((x + (1 - k1) * (30 if left else 0), 430 + (0 if left else (1 - k1) * 30)), l1, "head", sz, S["text"], a * k1, anc + "m")
    pen.text((x + (1 - k2) * (30 if left else 0), 430 + sz * 1.1 + (0 if left else (1 - k2) * 30)), l2,
             "accent" if S["fonts"] == "editorial" else "head", sz, acc, a * k2, anc + "m")
    if sc.get("sub"):
        pen.block(x, 430 + sz * 2.4, sc["sub"], "body", 36, S["muted"], a * pr(u, 1.2, 1.8), 880, 2, anc)
    # simple motif: a tiny animated network under the title
    kk = pr(u, 1.0, 2.0)
    random.seed(3)
    pts = [(random.uniform(140, 940), random.uniform(820, 960)) for _ in range(9)]
    for i in range(len(pts) - 1):
        pen.d.line((pts[i], pts[i + 1]), fill=rgba(S["edge"], a * kk * .8), width=2)
    for i, (px, py) in enumerate(pts):
        r = 6 + 3 * math.sin(u * 3 + i)
        pen.d.ellipse((px - r, py - r, px + r, py + r), fill=rgba(S["acc"][i % len(S["acc"])], a * kk))


def _label_in(pen, box, label, sub, color, a, big=34, small=24):
    x0, y0, x1, y1 = box
    w = x1 - x0 - 30
    S = pen.S
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    tc = S["text"]
    if S["node"] == "block":
        tc = S["text"]
    if sub:
        lines, sz = pen.wrap(label, "bold", big, w, 2)
        sl, ssz = pen.wrap(sub, "body", small, w, 2)
        th = len(lines) * sz * 1.1 + 8 + len(sl) * ssz * 1.15
        y = cy - th / 2 + sz * .55
        for l in lines:
            pen.text((cx, y), l, "bold", sz, tc, a, "mm"); y += sz * 1.1
        y += 8 - sz * .1 + ssz * .5
        for l in sl:
            pen.text((cx, y), l, "body", ssz, S["muted"] if S["node"] != "glass" else (205, 205, 230), a, "mm"); y += ssz * 1.15
    else:
        pen.block(cx, cy, label, "bold", big, tc, a, w, 2)


def sc_flow(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    nodes = sc["nodes"][:6]
    n = len(nodes)
    ts = reveal_times(n, dur)
    top = 185 + hh + 50
    bottom = 900
    if n <= 3:
        # horizontal row
        bw, bh = (880 - (n - 1) * 70) / n, 220
        y0 = (top + bottom) / 2 - bh / 2
        boxes = [(100 + i * (bw + 70), y0, 100 + i * (bw + 70) + bw, y0 + bh) for i in range(n)]
        links = [((b[2] + 8, (b[1] + b[3]) / 2), (boxes[i + 1][0] - 8, (b[1] + b[3]) / 2)) for i, b in enumerate(boxes[:-1])]
    else:
        # vertical snake: two columns, top to bottom
        rows = math.ceil(n / 2)
        bh = min(200, (bottom - top - (rows - 1) * 70) / rows)
        bw = 380
        top = top + max(0, (bottom - top - (rows * bh + (rows - 1) * 70)) / 2)
        boxes = []
        for i in range(n):
            r, c = i // 2, i % 2
            if r % 2 == 1:
                c = 1 - c
            x0 = 110 + c * 480
            y0 = top + r * (bh + 70)
            boxes.append((x0, y0, x0 + bw, y0 + bh))
        links = []
        for i in range(n - 1):
            b, nb = boxes[i], boxes[i + 1]
            if abs(b[1] - nb[1]) < 1:  # same row
                if nb[0] > b[0]:
                    links.append(((b[2] + 8, (b[1] + b[3]) / 2), (nb[0] - 8, (nb[1] + nb[3]) / 2)))
                else:
                    links.append(((b[0] - 8, (b[1] + b[3]) / 2), (nb[2] + 8, (nb[1] + nb[3]) / 2)))
            else:
                links.append((((b[0] + b[2]) / 2, b[3] + 8), ((nb[0] + nb[2]) / 2, nb[1] - 8)))
    for i, (lab, sub) in enumerate([(x[0], x[1] if len(x) > 1 else "") for x in nodes]):
        k = pr(u, ts[i], ts[i] + .45)
        c = S["acc"][i % len(S["acc"])]
        active = 1.0 if (i == n - 1 and u >= ts[i]) or (u >= ts[i] and (i + 1 >= n or u < ts[i + 1])) else 0.35
        bx = boxes[i]
        off = (1 - k) * 30
        box = (bx[0], bx[1] + off, bx[2], bx[3] + off)
        pen.node(box, c, a * k, active)
        _label_in(pen, box, lab, sub, c, a * k)
        if S["node"] in ("box", "bracket", "block", "card"):
            pen.text((box[0] + 16, box[1] + 22), f"{i + 1:02d}", "mono", 20, c, a * k * .9, "lm")
        if i < n - 1:
            kl = pr(u, ts[i] + .3, ts[i + 1])
            pen.connector(links[i][0], links[i][1], c, a, kl, u)


def sc_cycle(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    nodes = sc["nodes"][:6]
    n = len(nodes)
    ts = reveal_times(n, dur)
    cx, cy = W / 2, 185 + hh + (900 - 185 - hh) / 2 + 20
    R = min(300, (900 - 185 - hh) / 2 - 40)
    pen.d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=rgba(S["edge"], a), width=3)
    # moving dot trail
    ang = -math.pi / 2 + u * 1.4
    for j in range(30):
        aa = ang - j * .05
        x, y = cx + R * math.cos(aa), cy + R * math.sin(aa)
        pen.d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=rgba(S["acc"][0], a * (1 - j / 30)))
    if sc.get("center"):
        pen.block(cx, cy, sc["center"], "head", 36, S["text"], a * pr(u, .3, .9), max(160, 2 * (R - 160)), 3)
    bw, bh = 260, 110
    for i, nd in enumerate(nodes):
        lab, sub = nd[0], nd[1] if len(nd) > 1 else ""
        k = pr(u, ts[i], ts[i] + .45)
        aa = -math.pi / 2 + i * 2 * math.pi / n
        x, y = cx + R * math.cos(aa), cy + R * math.sin(aa)
        x = min(max(x, 60 + bw / 2), W - 60 - bw / 2)
        c = S["acc"][i % len(S["acc"])]
        box = (x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2)
        if S["node"] == "glass":  # translucent cards: mask the ring so it doesn't strike through the labels
            pen.rr(box, fill=rgba(S["bg"], 0.92 * a * k))
        pen.node(box, c, a * k, 1.0)
        _label_in(pen, box, lab, sub, c, a * k, 30, 20)


def sc_hub(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    nodes = sc["nodes"][:6]
    n = len(nodes)
    ts = reveal_times(n, dur, start=1.0)
    cx, cy = W / 2, 185 + hh + (900 - 185 - hh) / 2 + 20
    R = min(320, (900 - 185 - hh) / 2 - 20)
    kc = pr(u, .2, .8)
    c0 = S["acc"][0]
    r0 = 120 * kc
    if S["node"] in ("pill", "glass"):
        for g in range(4, 0, -1):
            pen.d.ellipse((cx - r0 - g * 12, cy - r0 - g * 12, cx + r0 + g * 12, cy + r0 + g * 12), outline=rgba(c0, a * kc * .1 * g), width=3)
        pen.d.ellipse((cx - r0, cy - r0, cx + r0, cy + r0), fill=rgba(mix(S["bg"], c0, .35), a * kc), outline=rgba(c0, a * kc), width=4)
    else:
        pen.node((cx - 150, cy - 70, cx + 150, cy + 70), c0, a * kc, 1)
    pen.block(cx, cy, sc.get("center", ""), "head", 40, S["text"], a * kc, 220, 2)
    bw, bh = 250, 100
    for i, nd in enumerate(nodes):
        lab, sub = nd[0], nd[1] if len(nd) > 1 else ""
        k = pr(u, ts[i], ts[i] + .45)
        aa = -math.pi / 2 + i * 2 * math.pi / n + (math.pi / n if n in (2, 4) else 0)
        x, y = cx + R * math.cos(aa), cy + R * math.sin(aa)
        x = min(max(x, 60 + bw / 2), W - 60 - bw / 2)
        c = S["acc"][(i + 1) % len(S["acc"])]
        pen.connector((cx + 130 * math.cos(aa), cy + 130 * math.sin(aa)),
                      (x - (bw / 2 + 6) * math.cos(aa) * .9, y - (bh / 2 + 6) * math.sin(aa)), c, a * k, k, u)
        box = (x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2)
        pen.node(box, c, a * k, 1.0)
        _label_in(pen, box, lab, sub, c, a * k, 30, 20)


def sc_stack(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    layers = sc["layers"][:5]
    n = len(layers)
    ts = reveal_times(n, dur)
    top, bottom = 185 + hh + 60, 900
    lh = min(140, (bottom - top - (n - 1) * 18) / n)
    for i, ly in enumerate(layers):  # i=0 is the bottom layer
        lab, sub = ly[0], ly[1] if len(ly) > 1 else ""
        k = pr(u, ts[i], ts[i] + .5)
        y1 = bottom - i * (lh + 18)
        y0 = y1 - lh
        inset = i * 26
        c = S["acc"][i % len(S["acc"])]
        drop = (1 - k) * -60
        box = (120 + inset, y0 + drop, 960 - inset, y1 + drop)
        pen.node(box, c, a * k, 1.0 if i == n - 1 or u < (ts[i + 1] if i + 1 < n else 1e9) else .5)
        x0, yy0, x1, yy1 = box
        pen.text((x0 + 30, (yy0 + yy1) / 2 - (12 if sub else 0)), lab, "bold", 34, S["text"], a * k, "lm")
        if sub:
            pen.text((x0 + 30, (yy0 + yy1) / 2 + 24), sub, "body", 24, S["muted"], a * k, "lm")
        pen.text((x1 - 24, (yy0 + yy1) / 2), f"L{i + 1}", "mono", 22, c, a * k, "rm")


def sc_bars(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    items = sc["items"][:6]
    n = len(items)
    ts = reveal_times(n, dur, end_frac=.6)
    vmax = max(float(v) for _, v in items) or 1
    top, bottom = 185 + hh + 70, 880
    gap = (bottom - top) / n
    bh = min(70, gap * .55)
    unit = sc.get("unit", "")
    for i, (lab, val) in enumerate(items):
        val = float(val)
        k = pr(u, ts[i], ts[i] + 1.0)
        y = top + i * gap + 34
        c = S["acc"][i % len(S["acc"])]
        pen.text((100, y - 26), str(lab), "bold", 28, S["text"], a * pr(u, ts[i], ts[i] + .3), "lm")
        x1 = 100 + 720 * (val / vmax) * k
        if S["node"] == "block" or S["node"] == "box" or S["node"] == "bracket":
            pen.d.rectangle((100, y, max(100, x1), y + bh), fill=rgba(c, a))
        else:
            pen.rr((100, y, max(100 + bh, x1), y + bh), fill=rgba(c, a * (1 if k > 0 else 0)), r=bh / 2 if S["node"] == "pill" else None)
        num = val * k
        s = (f"{num:,.0f}" if val >= 100 or float(val).is_integer() else f"{num:.1f}") + unit
        pen.text((max(100 + bh, x1) + 18, y + bh / 2), s, "head", 34, S["text"], a * pr(u, ts[i], ts[i] + .3), "lm")


def sc_stats(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    items = sc["items"][:4]
    n = len(items)
    ts = reveal_times(n, dur)
    top = 185 + hh + 60
    cols = 2 if n > 2 else n
    rows = math.ceil(n / cols)
    cw, ch = (880 - (cols - 1) * 40) / cols, min(300, (880 - top - (rows - 1) * 40) / rows)
    for i, it in enumerate(items):
        big, lab = it[0], it[1]
        k = pr(u, ts[i], ts[i] + .5)
        r, c_ = i // cols, i % cols
        x0, y0 = 100 + c_ * (cw + 40), top + r * (ch + 40)
        c = S["acc"][i % len(S["acc"])]
        box = (x0, y0 + (1 - k) * 30, x0 + cw, y0 + ch + (1 - k) * 30)
        pen.node(box, c, a * k, 1.0)
        bsz = pen.fit(str(big), "head", 96, cw - 50)
        pen.text(((box[0] + box[2]) / 2, box[1] + ch * .40), str(big), "head", bsz, c, a * k, "mm")
        pen.block((box[0] + box[2]) / 2, box[1] + ch * .76, lab, "body", 28, S["text"], a * k, cw - 50, 2)


def sc_compare(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    L, R = sc["left"], sc["right"]
    top = 185 + hh + 50
    half = dur * .45
    for side, data, x0, c, t0 in (("l", L, 90, S["acc"][0], .3), ("r", R, 580, S["acc"][1], half)):
        k = pr(u, t0, t0 + .5)
        box = (x0, top, x0 + 410, 900)
        pen.node(box, c, a * k, 1.0)
        pen.block(x0 + 205, top + 60, data["title"], "head", 44, c, a * k, 360, 2)
        pts = data.get("points", [])[:4]
        tsp = [t0 + .4 + i * min(.8, (half - .6) / max(1, len(pts))) for i in range(len(pts))]
        for j, pt in enumerate(pts):
            kj = pr(u, tsp[j], tsp[j] + .4)
            y = top + 150 + j * min(130, (900 - top - 200) / max(1, len(pts) - 1) if len(pts) > 1 else 130)
            pen.d.ellipse((x0 + 30, y - 8, x0 + 46, y + 8), fill=rgba(c, a * kj))
            lines, sz = pen.wrap(pt, "body", 30, 330, 3)
            yy = y - (len(lines) - 1) * sz * .6
            for l in lines:
                pen.text((x0 + 62, yy), l, "body", sz, S["text"], a * kj, "lm"); yy += sz * 1.2
    kv = pr(u, half - .2, half + .3)
    pen.text((W / 2 + 0, (top + 900) / 2), "vs", "head", 36, S["muted"], a * kv, "mm")


def sc_list(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    items = sc["items"][:6]
    n = len(items)
    ts = reveal_times(n, dur)
    top = 185 + hh + 50
    gap = min(130, (900 - top) / n)
    for i, it in enumerate(items):
        k = pr(u, ts[i], ts[i] + .4)
        y = top + i * gap + gap / 2
        c = S["acc"][i % len(S["acc"])]
        x = 100 + (1 - k) * 40
        num = f"{i + 1}"
        if S["node"] in ("pill", "glass"):
            pen.d.ellipse((x, y - 34, x + 68, y + 34), fill=rgba(mix(S["bg"], c, .35), a * k), outline=rgba(c, a * k), width=3)
            pen.text((x + 34, y), num, "head", 34, S["text"], a * k, "mm")
        elif S["node"] == "bracket":
            pen.text((x, y), f"[{num}]", "head", 34, c, a * k, "lm")
        else:
            pen.d.rectangle((x, y - 34, x + 68, y + 34), fill=rgba(c, a * k))
            pen.text((x + 34, y), num, "head", 34, S["bg"], a * k, "mm")
        lines, sz = pen.wrap(it, "bold", 38, 760, 2)
        yy = y - (len(lines) - 1) * sz * .6
        for l in lines:
            pen.text((x + 100, yy), l, "bold", sz, S["text"], a * k, "lm"); yy += sz * 1.2


def sc_timeline(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    items = sc["items"][:6]
    n = len(items)
    ts = reveal_times(n, dur)
    y = (185 + hh + 900) / 2 + 20
    kl = pr(u, .2, ts[-1] + .5)
    pen.d.line((100, y, 100 + 880 * kl, y), fill=rgba(S["edge"], a), width=5)
    for i, (when, lab) in enumerate([(x[0], x[1]) for x in items]):
        k = pr(u, ts[i], ts[i] + .4)
        x = 140 + i * (800 / max(1, n - 1))
        c = S["acc"][i % len(S["acc"])]
        r = 14 * k
        pen.d.ellipse((x - r, y - r, x + r, y + r), fill=rgba(c, a))
        up = i % 2 == 0
        pen.text((x, y + (-70 if up else 70)), when, "head", 32, c, a * k, "mm")
        pen.block(x, y + (-150 if up else 150), lab, "body", 26, S["text"], a * k, 190, 3)


def sc_pipeline(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    ins, outs = sc.get("inputs", [])[:3], sc.get("outputs", [])[:3]
    cy = (185 + hh + 900) / 2 + 20
    ki = pr(u, .3, .9)
    for i, t_ in enumerate(ins):
        y = cy + (i - (len(ins) - 1) / 2) * 130
        box = (80, y - 50, 330, y + 50)
        pen.node(box, S["acc"][2], a * pr(u, .3 + i * .3, .7 + i * .3), 1)
        pen.connector((336, y), (384, cy + (y - cy) * .3), S["acc"][2], a, pr(u, 1.2, 1.8), u)
        pen.block(205, y, t_, "bold", 28, S["text"], a * pr(u, .3 + i * .3, .7 + i * .3), 220, 2)
    kc = pr(u, 1.2, 1.8)
    core = (390, cy - 150, 690, cy + 150)
    pen.node(core, S["acc"][0], a * kc, 1)
    pen.block(540, cy, sc.get("core", "AI model"), "head", 46, S["text"], a * kc, 260, 3)
    if u > 1.8:
        for j in range(12):
            ph = ((u - 1.8) * .9 + j / 12) % 1
            x = 330 + ph * 420
            if 380 < x < 700:
                continue
            yy = cy + math.sin(ph * 6 + j) * 40 * (1 - ph)
            c = S["acc"][2] if x < 540 else S["acc"][1]
            pen.d.ellipse((x - 6, yy - 6, x + 6, yy + 6), fill=rgba(c, a * .9))
    t0 = max(2.4, dur * .45)
    for i, t_ in enumerate(outs):
        k = pr(u, t0 + i * .35, t0 + .4 + i * .35)
        y = cy + (i - (len(outs) - 1) / 2) * 130
        box = (750, y - 50, 1000, y + 50)
        pen.connector((696, cy + (y - cy) * .3), (744, y), S["acc"][1], a, k, u)
        pen.node(box, S["acc"][1], a * k, 1)
        pen.block(875, y, t_, "bold", 28, S["text"], a * k, 220, 2)


def sc_funnel(pen, sc, u, dur, a, p):
    S = pen.S
    hh = draw_heading(pen, sc.get("heading"), u, a)
    items = sc["items"][:5]
    n = len(items)
    ts = reveal_times(n, dur)
    top = 185 + hh + 60
    lh = min(130, (900 - top - (n - 1) * 14) / n)
    for i, it in enumerate(items):
        k = pr(u, ts[i], ts[i] + .45)
        y0 = top + i * (lh + 14)
        inset = i * 60
        c = S["acc"][i % len(S["acc"])]
        pts = [(100 + inset, y0), (980 - inset, y0), (980 - inset - 30, y0 + lh), (100 + inset + 30, y0 + lh)]
        pen.d.polygon(pts, fill=rgba(mix(S["bg"], c, .55), a * k), outline=rgba(c, a * k))
        pen.block(W / 2, y0 + lh / 2, it, "bold", 34, S["text"], a * k, 760 - 2 * inset, 2)


def sc_takeaway(pen, sc, u, dur, a, p):
    S = pen.S
    text, hl = sc.get("text", ""), sc.get("highlight", "")
    left = S["align"] == "left"
    lines, sz = pen.wrap(text, "head", 84, 880, 4)
    total = len(lines) * sz * 1.15
    y = H / 2 - total / 2 + sz * .5
    for i, l in enumerate(lines):
        k = pr(u, .2 + i * .25, .7 + i * .25)
        color = S["acc"][0] if hl and hl.lower() in l.lower() else S["text"]
        kind = "accent" if (color != S["text"] and S["fonts"] == "editorial") else "head"
        pen.text((90 if left else W / 2, y + (1 - k) * 20), l, kind, sz, color, a * k, "lm" if left else "mm")
        y += sz * 1.15
    k = pr(u, 1.2, 2.0)
    pen.d.line(((90 if left else W / 2 - 120), y + 20, (90 + 240 * k if left else W / 2 - 120 + 240 * k), y + 20),
               fill=rgba(S["acc"][0], a), width=5)


SCENES = {"title": sc_title, "flow": sc_flow, "cycle": sc_cycle, "hub": sc_hub, "stack": sc_stack, "bars": sc_bars,
          "stats": sc_stats, "compare": sc_compare, "list": sc_list, "timeline": sc_timeline, "pipeline": sc_pipeline,
          "funnel": sc_funnel, "takeaway": sc_takeaway}


def sc_outro(pen, u, a):
    S = pen.S
    lw = 600
    lg_h = int(M.B.LOGO.height * lw / M.B.LOGO.width)
    x, y = (W - lw) // 2, 330
    k = pr(u, 0, .6)
    pen.rr((x - 30, y - 25, x + lw + 30, y + lg_h + 25), fill=S["bg"] + (255,), r=30)
    if k > 0:
        M.B.logo(pen.img, x, y, w=lw)
        if k < 1:
            region = pen.img.crop((x - 30, y - 25, x + lw + 30, y + lg_h + 25))
            pen.img.paste(Image.blend(Image.new("RGB", region.size, S["bg"]), region, k), (x - 30, y - 25))
    pen.text((W / 2, y + lg_h + 110), "Follow AIPOOOL", "head", 54, S["text"], a * pr(u, .3, .9), "mm")
    pen.text((W / 2, y + lg_h + 180), "to stay ahead in the race of Tech & AI", "body", 34, S["acc"][0], a * pr(u, .6, 1.2), "mm")


# ---------------- build ----------------
def build(p, out_dir):
    st = pick_style(p)
    ctx = Ctx(st)
    S = ctx.S
    scenes = p["scenes"]
    vo_path = os.path.join(out_dir, p["id"] + "_vo.mp3")
    os.environ["ELEVENLABS_VOICE_ID"] = p.get("voice", VOICE_ID)
    import json, hashlib
    says = [s["say"] for s in scenes] + ["outro"]
    key = hashlib.sha1(json.dumps([os.environ["ELEVENLABS_VOICE_ID"]] + says).encode()).hexdigest()
    cache = vo_path + ".json"
    res = None
    if os.path.exists(vo_path) and os.path.exists(cache):
        c = json.load(open(cache))
        if c.get("key") == key:
            res = (vo_path, c["starts"])
    if res is None:
        res = M.voiceover(says, vo_path)
        if res:
            json.dump({"key": key, "starts": res[1]}, open(cache, "w"))
    if res:
        starts = [M.VO_START + s for s in res[1]]
        END = M.VO_START + M.duration(vo_path) + 1.4
    else:  # no key: fixed timing, music only
        starts, t = [], 0.4
        for s in scenes + [{"say": "outro"}]:
            starts.append(t); t += max(4.0, len(s["say"].split()) / 2.6)
        END = t + 1.0
    starts.append(END)
    bg = make_bg(S)
    XF = 0.35
    n = len(scenes)

    def frame(t):
        img = bg.copy()
        pen = Pen(ctx, img)
        deco(pen, t)
        si = 0
        for i in range(n + 1):
            if t >= starts[i] or i == 0:
                si = i
        u = t - starts[si]
        nxt = starts[si + 1]
        a = (pr(u, 0, XF) if si else pr(u, 0, .3))
        a = min(a, 1 - pr(t, nxt - XF, nxt)) if si < n else min(a, 1 - pr(t, END - .8, END))
        if si < n:
            sc = scenes[si]
            chrome(pen, t, END, si, si > 0, a if si > 0 else 0, p["tag"])
            SCENES[sc["type"]](pen, sc, u, nxt - starts[si], a, p)
            if sc.get("note"):
                pen.block(W / 2, 945, sc["note"], "body", 28, S["muted"], a * pr(u, .8, 1.4), 900, 2)
            if sc.get("source"):
                pen.text((W / 2, 1000), sc["source"], "light", 20, S["muted"], a * .85, "mm")
        else:
            sc_outro(pen, u, a)
            chrome(pen, t, END, si, False, 0, p["tag"])
        return img

    silent = os.path.join(out_dir, p["id"] + "_silent.mp4")
    tmp = silent + ".tmp.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24",
                             "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(END * FPS)):
        proc.stdin.write(frame(i / FPS).tobytes())
    proc.stdin.close(); proc.wait()
    os.replace(tmp, silent)
    out = os.path.join(out_dir, p["id"] + ".mp4")
    if res:
        M.mix_voice(silent, vo_path, out, M.VO_START)
    else:
        M.add_music(silent, out)
    os.remove(silent)
    # preview frames: middle of each scene
    for i in range(n):
        tm = (starts[i] + starts[i + 1]) / 2 + 0.6
        frame(min(tm, starts[i + 1] - 0.4)).save(os.path.join(out_dir, f"{p['id']}_s{i}.jpg"), quality=85)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{(starts[1] + starts[2]) / 2:.2f}", "-i", out, "-frames:v", "1",
                    os.path.join(out_dir, p["id"] + "_frame.jpg")], check=True)
    print(f"{p['id']}: style={st} voice={'yes' if res else 'NO'} dur={END:.1f}s scenes={[s['type'] for s in scenes]}")
    return out


def caption(p, FOOT, BASE):
    return f"{p['body'].strip()}\n\n{FOOT}\n\n{BASE} {p['tags']}".strip()


def preview(p, out_dir, times=None):
    """Render stills only (no voice, no video): one per scene, using fixed timing. For quick layout checks."""
    st = pick_style(p); ctx = Ctx(st)
    bg = make_bg(ctx.S)
    for i, sc in enumerate(p["scenes"] + [{"type": "outro"}]):
        img = bg.copy(); pen = Pen(ctx, img); deco(pen, 3)
        if sc["type"] == "outro":
            sc_outro(pen, 3, 1)
        else:
            chrome(pen, 10 + i, 60, i, i > 0, 1 if i > 0 else 0, p["tag"])
            SCENES[sc["type"]](pen, sc, 9.0, 9.0, 1.0, p)
            if sc.get("note"):
                pen.block(W / 2, 945, sc["note"], "body", 28, ctx.S["muted"], 1, 900, 2)
            if sc.get("source"):
                pen.text((W / 2, 1000), sc["source"], "light", 20, ctx.S["muted"], .85, "mm")
        img.save(os.path.join(out_dir, f"{p['id']}_p{i}.jpg"), quality=85)
    return st


if __name__ == "__main__":
    spec, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    sp = importlib.util.spec_from_file_location("spec", spec)
    mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    FOOT = getattr(mod, "FOOT", "Follow AIPOOOL to stay ahead in the race of Tech & AI.\nSubscribe to our newsletter on LinkedIn: https://lnkd.in/gnUKzght")
    BASE = getattr(mod, "BASE", "#tech #innovation #AI #AIautomation #ArtificialIntelligence")
    only_preview = "--preview" in sys.argv
    for p in mod.EXPLAINERS:
        if only_preview:
            print(p["id"], preview(p, out_dir))
            continue
        build(p, out_dir)
        open(os.path.join(out_dir, p["id"] + ".txt"), "w").write(caption(p, FOOT, BASE))
