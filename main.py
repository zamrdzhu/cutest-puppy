#!/usr/bin/env python3
"""Draw the Cutest Puppy — a deterministic procedural puppy portrait.

Writes exactly one file: /output/entry.png (1024x1024 PNG, < 1 MiB).
Pure Pillow, no network, no randomness, no clock: the same bytes on
every run, so the grader's two runs are byte-identical.

The puppy: a golden pup with big floppy ears, huge glossy eyes,
rosy cheeks, a tiny pink tongue and a little red bow, sitting against
a soft peach sky with bokeh and floating hearts. Drawn at 4x and
downscaled with Lanczos for smooth, soft edges.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

SS = 4                      # supersampling factor
W = H = 1024                # final size
OUT = os.environ.get("PUPPY_OUTPUT", "/output/entry.png")

# --- palette ---------------------------------------------------------------
BG_TOP = (255, 246, 232)
BG_BOTTOM = (255, 221, 190)
FUR = (242, 193, 132)       # golden coat
FUR_LIGHT = (251, 227, 184)  # muzzle / belly
FUR_DARK = (156, 107, 48)   # floppy ears
EAR_INNER = (201, 138, 75)
DARK = (58, 36, 24)         # eyes / nose outline
NOSE = (91, 58, 41)
TONGUE = (242, 140, 160)
BLUSH = (245, 163, 163)
BOW = (232, 93, 117)
BOW_DARK = (200, 62, 88)
HEART = (242, 160, 181)
WHITE = (255, 255, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def s(v):
    """Scale a 1024-space coordinate to the supersampled canvas."""
    return int(round(v * SS))


def new_layer():
    return Image.new("RGBA", (s(W), s(H)), (0, 0, 0, 0))


def heart_points(cx, cy, size):
    """Classic parametric heart, centred at (cx, cy), `size` wide."""
    pts = []
    for i in range(121):
        t = 2.0 * math.pi * i / 120
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * size / 32.0, cy - y * size / 32.0))
    return pts


def rotated_ellipse(base, cx, cy, rx, ry, angle_deg, fill):
    """Paste a rotated ellipse onto `base` (all coords in 1024 space)."""
    side = int((rx + ry) * 2.6)
    layer = Image.new("RGBA", (s(side), s(side)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    ox = oy = s(side) // 2
    d.ellipse([ox - s(rx), oy - s(ry), ox + s(rx), oy + s(ry)], fill=fill + (255,))
    layer = layer.rotate(angle_deg, resample=Image.BICUBIC)
    base.alpha_composite(layer, (s(cx) - ox, s(cy) - oy))


def sparkle(d, cx, cy, r, fill):
    """A little four-point star sparkle."""
    d.polygon([
        (s(cx), s(cy - r)), (s(cx + r * 0.22), s(cy - r * 0.22)),
        (s(cx + r), s(cy)), (s(cx + r * 0.22), s(cy + r * 0.22)),
        (s(cx), s(cy + r)), (s(cx - r * 0.22), s(cy + r * 0.22)),
        (s(cx - r), s(cy)), (s(cx - r * 0.22), s(cy - r * 0.22)),
    ], fill=fill + (255,))


def draw() -> Image.Image:
    img = Image.new("RGB", (s(W), s(H)))
    d = ImageDraw.Draw(img)

    # --- background: soft vertical peach gradient -------------------------
    for y in range(s(H)):
        d.line([(0, y), (s(W), y)], fill=lerp(BG_TOP, BG_BOTTOM, y / s(H)))

    # --- bokeh: soft out-of-focus circles ----------------------------------
    bokeh = new_layer()
    bd = ImageDraw.Draw(bokeh)
    for (cx, cy, r, a) in [
        (150, 180, 46, 70), (880, 150, 60, 60), (930, 620, 40, 55),
        (90, 700, 55, 50), (700, 90, 34, 65), (330, 120, 26, 60),
    ]:
        bd.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)],
                   fill=WHITE + (a,))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
              bokeh.filter(ImageFilter.GaussianBlur(s(14)))).convert("RGB"), (0, 0))

    # --- floating hearts ----------------------------------------------------
    hearts = new_layer()
    hd = ImageDraw.Draw(hearts)
    for (cx, cy, size, a) in [(140, 210, 52, 210), (892, 196, 42, 200), (912, 730, 34, 190)]:
        hd.polygon(heart_points(s(cx), s(cy), s(size)), fill=HEART + (a,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), hearts).convert("RGB"), (0, 0))

    # --- body: sitting pup, cream belly --------------------------------------
    d.ellipse([s(112), s(780), s(912), s(1240)], fill=FUR_LIGHT)

    # --- floppy ears (behind the head) ---------------------------------------
    ear_layer = new_layer()
    rotated_ellipse(ear_layer, 218, 430, 100, 215, 24, FUR_DARK)
    rotated_ellipse(ear_layer, 806, 430, 100, 215, -24, FUR_DARK)
    rotated_ellipse(ear_layer, 232, 450, 62, 150, 24, EAR_INNER)
    rotated_ellipse(ear_layer, 792, 450, 62, 150, -24, EAR_INNER)
    img.paste(Image.alpha_composite(img.convert("RGBA"), ear_layer).convert("RGB"), (0, 0))

    # --- head -----------------------------------------------------------------
    d.ellipse([s(192), s(200), s(832), s(800)], fill=FUR)

    # forehead tuft: three soft spikes
    d.polygon([(s(468), s(232)), (s(492), s(168)), (s(516), s(232))], fill=FUR)
    d.polygon([(s(500), s(228)), (s(528), s(158)), (s(552), s(228))], fill=FUR)
    d.polygon([(s(536), s(232)), (s(560), s(172)), (s(580), s(232))], fill=FUR)

    # --- muzzle ---------------------------------------------------------------
    d.ellipse([s(322), s(560), s(702), s(760)], fill=FUR_LIGHT)

    # --- blush (soft, blurred) -------------------------------------------------
    blush = new_layer()
    bld = ImageDraw.Draw(blush)
    bld.ellipse([s(275), s(600), s(385), s(660)], fill=BLUSH + (200,))
    bld.ellipse([s(639), s(600), s(749), s(660)], fill=BLUSH + (200,))
    blush = blush.filter(ImageFilter.GaussianBlur(s(12)))
    img.paste(Image.alpha_composite(img.convert("RGBA"), blush).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)

    # --- eyes: huge, glossy -----------------------------------------------------
    for (ex, ey, flip) in [(390, 500, -1), (634, 500, 1)]:
        # lashes first (behind the eye)
        for k, ang in enumerate((-38, -14, 12)):
            a = math.radians(ang + (90 if flip < 0 else 90))
            x0 = ex + 52 * math.cos(math.radians(-62 + k * 26)) * flip
            y0 = ey - 52 * math.sin(math.radians(62 - k * 26)) + 8
            x1 = ex + 74 * math.cos(math.radians(-62 + k * 26)) * flip
            y1 = ey - 74 * math.sin(math.radians(62 - k * 26)) + 8
            d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=DARK, width=s(7))
        # eyeball
        d.ellipse([s(ex - 60), s(ey - 62), s(ex + 60), s(ey + 62)], fill=DARK)
        # glossy highlights
        d.ellipse([s(ex - 34), s(ey - 40), s(ex - 2), s(ey - 8)], fill=WHITE)
        d.ellipse([s(ex + 14), s(ey + 14), s(ex + 34), s(ey + 34)], fill=WHITE)
        # gentle brow arc above
        d.arc([s(ex - 58), s(ey - 108), s(ex + 58), s(ey - 28)],
              start=200, end=340, fill=NOSE, width=s(8))

    # --- nose --------------------------------------------------------------------
    # rounded triangle nose with a shine
    d.polygon([(s(454), s(568)), (s(570), s(568)), (s(512), s(632))], fill=NOSE)
    d.ellipse([s(454), s(556), s(570), s(600)], fill=NOSE)
    d.ellipse([s(478), s(566), s(506), s(588)], fill=WHITE)

    # --- mouth + tongue ------------------------------------------------------------
    # philtrum
    d.line([(s(512), s(630)), (s(512), s(664))], fill=NOSE, width=s(7))
    # smile arcs
    d.arc([s(436), s(636), s(512), s(706)], start=10, end=165, fill=NOSE, width=s(8))
    d.arc([s(512), s(636), s(588), s(706)], start=15, end=170, fill=NOSE, width=s(8))
    # little pink tongue peeking out, just below the smile
    d.rounded_rectangle([s(476), s(672), s(548), s(738)], radius=s(34), fill=TONGUE)
    d.line([(s(512), s(694)), (s(512), s(726))], fill=(214, 96, 120), width=s(5))
    d.ellipse([s(488), s(680), s(506), s(696)], fill=(255, 182, 196))

    # --- front paws ------------------------------------------------------------------
    for px in (392, 632):
        d.ellipse([s(px - 96), s(884), s(px + 96), s(1010)], fill=FUR)
        # toe lines
        for tx in (px - 32, px + 32):
            d.arc([s(tx - 26), s(920), s(tx + 26), s(986)],
                  start=270, end=90, fill=NOSE, width=s(6))

    # --- little red bow on the right ear ----------------------------------------------
    bow = new_layer()
    bwd = ImageDraw.Draw(bow)
    bwd.polygon([(s(716), s(238)), (s(664), s(196)), (s(664), s(280))], fill=BOW + (255,))
    bwd.polygon([(s(724), s(238)), (s(776), s(196)), (s(776), s(280))], fill=BOW + (255,))
    bwd.ellipse([s(706), s(222), s(734), s(254)], fill=BOW_DARK + (255,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), bow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img)

    # --- sparkles -----------------------------------------------------------------------
    sparkle(d, 300, 300, 22, WHITE)
    sparkle(d, 726, 330, 15, WHITE)
    sparkle(d, 852, 470, 12, WHITE)

    return img.resize((W, H), Image.LANCZOS)


def main():
    img = draw()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
