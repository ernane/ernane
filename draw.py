#!/usr/bin/env python3
"""Draws assets/ernane.svg: a 215x80 pixel scene, one <rect> run at a time.

No dependencies. Change the text or the sprites below and run:  python3 draw.py
"""

import math
import random
from pathlib import Path

W, H = 215, 80
TITLE = "ERNANE SENA"
PROMPT = "PRESS START"

SKY = ["#06162e", "#091f40", "#0c2a55", "#10376c", "#154684", "#1b569c"]
GROUND, GROUND_RIM, GROUND_SHADE, CRATER = "#c3d1e8", "#f1f6ff", "#a9bbd8", "#8fa3c4"
RINGED, RINGED_BAND, RINGED_DARK, RING = "#ff9f43", "#ff7a59", "#c9603a", "#ffe9b8"
SEA, LAND, SEA_DARK = "#63c7ff", "#7be06a", "#2f7fc0"
LIT, WARM = "#ffd866", "#ff9f43"
WHITE, PINK, BLUE, PALE = "#ffffff", "#ff5d73", "#63c7ff", "#9fb4ff"
STEEL, STEEL_DARK, STEEL_DEEP = "#c7cfdd", "#7b8598", "#4a5266"
GLASS, GREEN = "#9ff5ff", "#7be06a"

FONT5 = {
    "A": ".###. #...# #...# ##### #...# #...# #...#", "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.", "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####", "F": "##### #.... #.... ####. #.... #.... #....",
    "G": ".###. #...# #.... #.### #...# #...# .###.", "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": "##### ..#.. ..#.. ..#.. ..#.. ..#.. #####", "J": "..### ...#. ...#. ...#. ...#. #..#. .##..",
    "K": "#...# #..#. #.#.. ##... #.#.. #..#. #...#", "L": "#.... #.... #.... #.... #.... #.... #####",
    "M": "#...# ##.## #.#.# #.#.# #...# #...# #...#", "N": "#...# ##..# #.#.# #..## #...# #...# #...#",
    "O": ".###. #...# #...# #...# #...# #...# .###.", "P": "####. #...# #...# ####. #.... #.... #....",
    "Q": ".###. #...# #...# #...# #.#.# #..#. .##.#", "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.", "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "U": "#...# #...# #...# #...# #...# #...# .###.", "V": "#...# #...# #...# #...# #...# .#.#. ..#..",
    "W": "#...# #...# #...# #.#.# #.#.# ##.## #...#", "X": "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    "Y": "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..", "Z": "##### ....# ...#. ..#.. .#... #.... #####",
    "-": "..... ..... ..... .###. ..... ..... .....", ".": "..... ..... ..... ..... ..... ..... ..#..",
    " ": "..... ..... ..... ..... ..... ..... .....",
}
FONT3 = {
    "A": ".#. #.# ### #.# #.#", "B": "##. #.# ##. #.# ##.", "C": ".## #.. #.. #.. .##", "D": "##. #.# #.# #.# ##.",
    "E": "### #.. ##. #.. ###", "F": "### #.. ##. #.. #..", "G": ".## #.. #.# #.# .##", "H": "#.# #.# ### #.# #.#",
    "I": "### .#. .#. .#. ###", "J": "..# ..# ..# #.# .#.", "K": "#.# #.# ##. #.# #.#", "L": "#.. #.. #.. #.. ###",
    "M": "#.# ### ### #.# #.#", "N": "##. #.# #.# #.# #.#", "O": ".#. #.# #.# #.# .#.", "P": "##. #.# ##. #.. #..",
    "Q": ".#. #.# #.# ### .##", "R": "##. #.# ##. #.# #.#", "S": ".## #.. .#. ..# ##.", "T": "### .#. .#. .#. .#.",
    "U": "#.# #.# #.# #.# ###", "V": "#.# #.# #.# #.# .#.", "W": "#.# #.# ### ### #.#", "X": "#.# #.# .#. #.# #.#",
    "Y": "#.# #.# .#. .#. .#.", "Z": "### ..# .#. #.. ###",
    "0": "### #.# #.# #.# ###", "1": ".#. ##. .#. .#. ###", "2": "##. ..# .#. #.. ###", "3": "##. ..# .#. ..# ##.",
    "4": "#.# #.# ### ..# ..#", "5": "### #.. ##. ..# ##.", "6": ".## #.. ### #.# ###", "7": "### ..# .#. .#. .#.",
    "8": "### #.# ### #.# ###", "9": "### #.# ### ..# ##.", " ": "... ... ... ... ...", "-": "... ... ### ... ...",
}
FONT3["\u00c3"] = FONT3["A"]  # the tilde is drawn above the cap line

SAUCER = [
    "........ggggg........",
    ".......ggaaagg.......",
    ".......gaeaeag.......",
    "...sssssssssssssss...",
    "ssLssssLsssLsssLssLss",
    "...ddddddddddddddd...",
    ".......DDDDDDD.......",
]
ROCKET = [
    "...r...",
    "..rrr..",
    "..www..",
    ".wwwww.",
    ".wwbww.",
    ".wwbww.",
    ".wwwww.",
    ".wwwww.",
    "rrwwwrr",
    "rr.d.rr",
]
ASTRONAUT = [
    "..WWWWW...",
    ".WWWWWWW..",
    ".WWvvvvW..",
    ".WWvhvvW..",
    ".WWvvvvW..",
    "..WWWWW...",
    "SWWWWWWW..",
    "SWWWrWWW..",
    "SWWWWWWW..",
    ".WWWWWWW..",
    ".WWS.WWS..",
    ".WW..WW...",
    ".kkk.kkk..",
]
FLAG = [
    "GGGGGGGGGGG",
    "GGGGYYYGGGG",
    "GGYYNNNYYGG",
    "GYYYwwwYYYG",
    "GGYYNNNYYGG",
    "GGGGYYYGGGG",
    "GGGGGGGGGGG",
]
FLAMES = [["..yyy..", "..yoy..", "...o..."], ["..yoy..", "...y...", "......."]]
SPRITE_COLORS = {
    "g": GLASS, "a": GREEN, "e": SKY[0], "s": STEEL, "L": LIT, "d": STEEL_DARK, "D": STEEL_DEEP,
    "r": PINK, "w": WHITE, "b": BLUE, "y": LIT, "o": WARM,
    "W": "#f4f6fb", "S": "#b9c4d9", "v": "#16264a", "h": BLUE, "k": "#5b6680",
    "G": "#009c3b", "Y": "#ffdf00", "N": "#002776",
}


class Layer(dict):
    """(x, y) -> colour. Anything off the canvas is dropped."""

    def put(self, x, y, colour):
        if 0 <= x < W and 0 <= y < H:
            self[(x, y)] = colour

    def box(self, x, y, w, h, colour):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.put(xx, yy, colour)

    def line(self, x0, y0, x1, y1, colour):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.put(x0, y0, colour)
            if (x0, y0) == (x1, y1):
                return
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def sprite(self, x, y, rows):
        for dy, row in enumerate(rows):
            for dx, ch in enumerate(row):
                if ch != ".":
                    self.put(x + dx, y + dy, SPRITE_COLORS[ch])

    def text(self, x, y, s, font, colour, scale=1):
        for ch in s:
            rows = font[ch].split()
            for dy, row in enumerate(rows):
                for dx, bit in enumerate(row):
                    if bit == "#":
                        self.box(x + dx * scale, y + dy * scale, scale, scale, colour)
            if ch == "\u00c3":
                for dx in (0, 1, 2):
                    self.put(x + dx, y - 2 + (dx == 1), colour)
            x += (len(rows[0]) + 1) * scale
        return x

    def svg(self):
        """Horizontal runs of one colour become one rect."""
        out = []
        for y in range(H):
            x = 0
            while x < W:
                colour = self.get((x, y))
                if colour is None:
                    x += 1
                    continue
                start = x
                while x < W and self.get((x, y)) == colour:
                    x += 1
                out.append(f'<rect x="{start}" y="{y}" width="{x - start}" height="1" fill="{colour}"/>')
        return "".join(out)


def scene() -> str:
    rnd = random.Random(6)

    # -- space
    back = Layer()
    for y in range(H):
        back.box(0, y, W, 1, SKY[min(len(SKY) - 1, y * len(SKY) // 70)])

    # -- stars: dots, a few four-point sparkles, three groups that twinkle
    twinkle = [Layer(), Layer(), Layer()]
    lettering = lambda x, y: (6 <= x <= 148 and 14 <= y <= 48) or (56 <= x <= 90 and 44 <= y <= 70)
    for _ in range(110):
        x, y = rnd.randrange(W), rnd.randrange(66)
        if lettering(x, y):
            continue
        pick = rnd.randrange(6)
        (twinkle[pick] if pick < 3 else back).put(x, y, rnd.choice([WHITE, WHITE, PALE]))
    for i, (x, y) in enumerate([(22, 5), (97, 4), (150, 7), (207, 38), (201, 58), (32, 58), (163, 60)]):
        layer = twinkle[i % 3]
        layer.put(x, y, WHITE)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            layer.put(x + dx, y + dy, PALE)

    # -- a ringed planet, top right. The far half of the ring goes behind it.
    px, py, pr = 192, 18, 8
    planet, ring_far, ring_near = Layer(), Layer(), Layer()
    for y in range(-pr, pr + 1):
        for x in range(-pr, pr + 1):
            if x * x + y * y <= pr * pr + 2:
                colour = RINGED_BAND if y in (-4, -3, 1, 5) else RINGED
                if (x + 4) ** 2 + (y + 4) ** 2 > (pr + 2) ** 2:
                    colour = RINGED_DARK
                planet.put(px + x, py + y, colour)
    for step in range(720):
        a = math.radians(step / 2)
        for rx, ry in ((15, 4), (13, 3)):
            x = round(math.cos(a) * rx)
            y = round(math.sin(a) * ry - x * 0.28)
            (ring_near if math.sin(a) > 0 else ring_far).put(px + x, py + y, RING)

    # -- a small blue world, far away
    wx, wy, wr = 122, 57, 4
    for y in range(-wr, wr + 1):
        for x in range(-wr, wr + 1):
            if x * x + y * y <= wr * wr + 1:
                back.put(wx + x, wy + y, SEA_DARK if (x + 2) ** 2 + (y + 2) ** 2 > 30 else SEA)
    for x, y in [(-2, -2), (-1, -2), (-2, -1), (-1, -1), (0, -1), (1, 1), (2, 1), (1, 2), (-3, 1)]:
        back.put(wx + x, wy + y, LAND)

    # -- the moon we are standing on: one long shallow arc with craters
    def surface(x: int) -> int:
        return round(480 - (414 ** 2 - (x - 107) ** 2) ** 0.5)

    moon = Layer()
    for x in range(W):
        top = surface(x)
        moon.put(x, top, GROUND_RIM)
        for y in range(top + 1, H):
            dither = (x + y) % 2 == 0 and y - top > 5
            moon.put(x, y, GROUND_SHADE if dither or y - top > 9 else GROUND)
    for cx, cy, rx in [(26, 79, 5), (58, 75, 4), (88, 72, 6), (112, 77, 3), (133, 71, 4), (168, 76, 5), (203, 79, 3)]:
        for x in range(-rx, rx + 1):
            if cy > surface(cx + x) + 1:
                moon.put(cx + x, cy, CRATER)
                if abs(x) < rx - 1 and cy + 1 < H:
                    moon.put(cx + x, cy + 1, GROUND_RIM)

    # -- someone got here first, and planted a flag
    # He lifts the pole and drives it in three times, then lets the flag fly.
    explorer, arm_down, arm_up, pole, dust = Layer(), Layer(), Layer(), Layer(), Layer()
    ax = 62
    feet = surface(ax + 4) - 1
    head = feet - len(ASTRONAUT) + 1
    explorer.sprite(ax, head, ASTRONAUT)
    suit = SPRITE_COLORS["W"]
    arm_down.box(ax + 8, head + 7, 2, 1, suit)
    arm_up.put(ax + 8, head + 6, suit)
    arm_up.put(ax + 9, head + 5, suit)
    pole_x = ax + 10
    base = surface(pole_x)
    pole.box(pole_x, feet - 18, 1, base - feet + 18, STEEL)
    for dx, dy in ((-2, 0), (2, 0), (-3, -1), (3, -1), (-1, -2), (2, -2)):
        dust.put(pole_x + dx, base - 1 + dy, GROUND_RIM)
    waves = []
    for frame in range(3):
        cloth = Layer()
        for dy, row in enumerate(FLAG):
            for dx, ch in enumerate(row):
                lift = round(0.8 * math.sin(dx / 10 * math.tau - frame * math.tau / 3)) if dx > 2 else 0
                cloth.put(pole_x + 1 + dx, feet - 17 + dy + lift, SPRITE_COLORS[ch])
        waves.append(cloth)

    # -- saucer, its beam, and the thing it is picking up
    ux, uy = 178, 45
    roof = surface(ux + 10)
    saucer = Layer()
    saucer.sprite(ux, uy, SAUCER)
    beam = "".join(
        f'<rect x="{ux + 7 - i // 4}" y="{uy + 7 + i}" width="{7 + 2 * (i // 4)}" height="1"/>'
        for i in range(roof - uy - 7)
    )

    # -- rocket and its two flame frames; it rises from behind the horizon
    rocket, flame_a, flame_b = Layer(), Layer(), Layer()
    rocket.sprite(152, 60, ROCKET)
    flame_a.sprite(152, 70, FLAMES[0])
    flame_b.sprite(152, 70, FLAMES[1])

    # -- a shooting star, now and then
    streak = Layer()
    for i, colour in enumerate([WHITE, WHITE, PALE, PALE, SKY[3]]):
        streak.put(160 + i * 2, 6 - i, colour)
        streak.put(161 + i * 2, 6 - i, colour)

    # -- lettering
    words, shadow, prompt = Layer(), Layer(), Layer()
    shadow.text(11, 19, TITLE, FONT5, PINK, scale=2)
    words.text(10, 18, TITLE, FONT5, WHITE, scale=2)
    prompt.text(10, 40, PROMPT, FONT3, WHITE)

    css = (
        ".tw{animation:tw 3s steps(1) infinite}.t2{animation-delay:-1s}.t3{animation-delay:-2s}"
        ".bob{animation:bob 1.6s steps(1) infinite}"
        ".blink{animation:blink 1.2s steps(1) infinite}"
        ".fa{animation:blink .24s steps(1) infinite}.fb{animation:blink .24s steps(1) -.12s infinite}"
        ".fly{animation:fly 16s steps(150) infinite}"
        ".lift{animation:lift 2.4s steps(12) infinite}"
        ".streak{animation:streak 9s steps(60) infinite}"
        ".up,.dust,.w2,.w3{opacity:0}"
        ".plant{animation:plant 6s steps(1) infinite}"
        ".up{animation:up 6s steps(1) infinite}.down{animation:down 6s steps(1) infinite}"
        ".dust{animation:dust 6s steps(1) infinite}"
        ".w1,.w2,.w3{animation:wave .9s steps(1) infinite}.w2{animation-delay:-.6s}.w3{animation-delay:-.3s}"
        "@keyframes plant{0%,16%,32%,48%,100%{transform:translateY(0)}10%,26%,42%{transform:translateY(-3px)}}"
        "@keyframes up{0%,16%,32%,48%,100%{opacity:0}10%,26%,42%{opacity:1}}"
        "@keyframes down{0%,16%,32%,48%,100%{opacity:1}10%,26%,42%{opacity:0}}"
        "@keyframes dust{0%,20%,36%,52%,100%{opacity:0}16%,32%,48%{opacity:1}}"
        "@keyframes wave{0%{opacity:1}33.33%,100%{opacity:0}}"
        "@keyframes tw{0%,100%{opacity:1}60%{opacity:.25}}"
        "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-1px)}}"
        "@keyframes blink{0%,100%{opacity:1}50%{opacity:0}}"
        "@keyframes fly{0%{transform:translateY(22px)}100%{transform:translateY(-128px)}}"
        "@keyframes lift{0%{transform:translateY(0);opacity:1}100%{transform:translateY(-18px);opacity:0}}"
        "@keyframes streak{0%,80%{opacity:0;transform:translate(24px,-12px)}82%{opacity:1}"
        "94%{opacity:1}100%{opacity:0;transform:translate(-36px,18px)}}"
        "@media (prefers-reduced-motion:reduce){*{animation:none!important}.streak{opacity:0}}"
    )
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 4}" height="{H * 4}" '
        'shape-rendering="crispEdges" role="img" aria-labelledby="t">',
        "<title id=\"t\">Ernane Sena. Pixel art of an astronaut planting the Brazilian flag on a "
        "moon, with a rocket and a flying saucer in deep blue space.</title>",
        f"<style>{css}</style>",
        back.svg(),
        f'<g class="tw">{twinkle[0].svg()}</g><g class="tw t2">{twinkle[1].svg()}</g><g class="tw t3">{twinkle[2].svg()}</g>',
        f'<g class="streak">{streak.svg()}</g>',
        ring_far.svg(), planet.svg(), ring_near.svg(),
        shadow.svg(),
        words.svg(),
        f'<g class="blink">{prompt.svg()}</g>',
        f'<g class="fly">{rocket.svg()}<g class="fa">{flame_a.svg()}</g><g class="fb">{flame_b.svg()}</g></g>',
        moon.svg(),
        explorer.svg(),
        f'<g class="down">{arm_down.svg()}</g><g class="up">{arm_up.svg()}</g>',
        f'<g class="plant">{pole.svg()}<g class="w1">{waves[0].svg()}</g><g class="w2">{waves[1].svg()}</g>'
        f'<g class="w3">{waves[2].svg()}</g></g>',
        f'<g class="dust">{dust.svg()}</g>',
        f'<g class="bob"><g fill="{GLASS}" fill-opacity=".22">{beam}</g>'
        f'<g class="lift"><rect x="{ux + 9}" y="{roof - 3}" width="3" height="3" fill="{LIT}"/></g>'
        f"{saucer.svg()}</g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    target = Path(__file__).resolve().parent / "assets" / "ernane.svg"
    target.parent.mkdir(exist_ok=True)
    target.write_text(scene())
    print(f"{target.name}: {target.stat().st_size / 1024:.0f} kB")
