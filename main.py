"""Guilty dog beside a ruined Christmas dinner. Pure-stdlib PNG art."""
import math
import os
import struct
import zlib

S = 1024
px = bytearray(S * S * 3)


def blend(x, y, color, a=1.0):
    if 0 <= x < S and 0 <= y < S:
        i = (y * S + x) * 3
        for k in range(3):
            px[i + k] = int(px[i + k] * (1 - a) + color[k] * a)


def fill(color):
    for i in range(S * S):
        px[i * 3:i * 3 + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color, rot=0.0, a=1.0):
    cr, sr = math.cos(rot), math.sin(rot)
    R = int(max(rx, ry)) + 2
    for y in range(int(cy - R), int(cy + R) + 1):
        for x in range(int(cx - R), int(cx + R) + 1):
            dx, dy = x - cx, y - cy
            u = (dx * cr + dy * sr) / rx
            v = (-dx * sr + dy * cr) / ry
            d = u * u + v * v
            if d <= 1.0:
                blend(x, y, color, a * min(1.0, (1.0 - d) * 16 + 0.6))


def circle(cx, cy, r, color, a=1.0):
    ellipse(cx, cy, r, r, color, 0.0, a)


def rect(x1, y1, x2, y2, color, a=1.0):
    for y in range(int(y1), int(y2) + 1):
        for x in range(int(x1), int(x2) + 1):
            blend(x, y, color, a)


def line(x1, y1, x2, y2, w, color, a=1.0):
    steps = int(max(abs(x2 - x1), abs(y2 - y1))) + 1
    for i in range(steps + 1):
        t = i / steps
        circle(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, w / 2, color, a)


def poly(points, color, a=1.0):
    ys = [p[1] for p in points]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        nodes = []
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) / (y2 - y1) * (x2 - x1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                blend(x, y, color, a)


def save(path):
    raw = b"".join(b"\x00" + bytes(px[y * S * 3:(y + 1) * S * 3])
                   for y in range(S))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", S, S, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)


WALL = (96, 44, 40)
FLOOR = (70, 46, 30)
DOG = (196, 148, 92)
DOG_D = (160, 112, 62)
CREAM = (240, 220, 180)


def scene():
    fill(WALL)
    rect(0, 640, S, S, FLOOR)
    for x in range(0, S, 128):
        line(x, 640, x - 60, S, 3, (56, 36, 22))
    # garland across the top
    for i in range(13):
        x = 40 + i * 78
        y = 60 + int(26 * math.sin(i * 1.1))
        circle(x, y, 17, (34, 96, 52))
        circle(x, y + 8, 7, (200, 40, 40) if i % 2 else (230, 180, 60))
    # Christmas tree, left
    for t in range(4):
        wdt = 70 + t * 52
        poly([(150, 190 + t * 95), (150 - wdt, 330 + t * 95),
              (150 + wdt, 330 + t * 95)], (30, 88, 48))
    rect(138, 560, 162, 620, (90, 60, 34))
    for (x, y, c) in [(110, 330, (220, 60, 60)), (190, 400, (240, 200, 80)),
                      (130, 470, (90, 140, 230)), (185, 300, (240, 200, 80)),
                      (105, 545, (220, 60, 60))]:
        circle(x, y, 13, c)
    circle(150, 175, 12, (250, 225, 120))
    # table, right of centre, cloth hanging crooked
    rect(520, 430, 990, 470, (150, 30, 34))
    poly([(520, 470), (990, 470), (960, 560), (560, 545)], (168, 40, 44))
    rect(545, 560, 575, 760, (90, 60, 34))
    rect(930, 560, 960, 760, (90, 60, 34))
    # tipped platter and spilled dinner on table and floor
    ellipse(700, 445, 120, 26, (225, 225, 230))
    ellipse(700, 440, 95, 18, (200, 200, 208))
    ellipse(690, 428, 62, 30, (172, 96, 40), 0.0)  # half-eaten turkey
    ellipse(668, 420, 20, 13, (150, 78, 32))
    ellipse(872, 452, 44, 12, (210, 160, 60))       # spilled mash
    ellipse(600, 470, 30, 9, (120, 60, 30))         # gravy pool on cloth
    for (x, y) in [(640, 800, ), (700, 845), (585, 870), (760, 810)]:
        ellipse(x, y, 26, 10, (110, 58, 28), 0.4)   # gravy puddles
    for (x, y, c) in [(655, 770, (200, 90, 40)), (725, 905, (90, 150, 70)),
                      (560, 815, (200, 90, 40)), (820, 880, (230, 190, 90)),
                      (610, 940, (90, 150, 70))]:
        circle(x, y, 14, c)                          # scattered food
    # gravy paw prints leading from table to the dog
    for (x, y, r) in [(520, 800, -0.5), (455, 845, 0.4), (395, 800, -0.4)]:
        ellipse(x, y, 17, 22, (105, 55, 26), r, 0.85)
        for dx in (-14, 0, 14):
            circle(x + dx, y - 24, 6, (105, 55, 26), 0.85)
    # the dog, sitting front-left of the table, caught in the act
    ellipse(330, 800, 118, 105, DOG)                 # body
    ellipse(330, 830, 78, 72, CREAM)                 # chest
    ellipse(215, 905, 52, 22, DOG_D)                 # haunch paws
    ellipse(445, 905, 52, 22, DOG_D)
    line(430, 760, 520, 880, 17, DOG_D)              # tucked tail, low
    circle(330, 585, 108, DOG)                       # head
    poly([(238, 540), (196, 668), (268, 640)], DOG_D)   # ears flopped down
    poly([(422, 540), (464, 668), (392, 640)], DOG_D)
    ellipse(330, 640, 62, 46, CREAM)                 # muzzle
    ellipse(330, 612, 20, 14, (40, 28, 22))          # nose
    line(330, 626, 330, 646, 4, (90, 60, 40))
    # guilty eyes: whites showing, pupils slid sideways toward the turkey
    for sgn in (-1, 1):
        ellipse(330 + sgn * 46, 552, 21, 24, (250, 248, 244))
        circle(330 + sgn * 46 + 10, 556, 10, (30, 22, 16))
        circle(330 + sgn * 46 + 13, 552, 3.5, (255, 255, 255))
        line(330 + sgn * 46 - 24, 516, 330 + sgn * 46 + 24, 508, 7,
             DOG_D)                                  # raised worried brows
    # gravy smeared on the muzzle and one paw resting on a drumstick
    ellipse(300, 652, 26, 10, (110, 58, 28), 0.2, 0.8)
    ellipse(368, 646, 18, 8, (110, 58, 28), -0.3, 0.8)
    line(238, 905, 196, 872, 15, (238, 228, 205))    # drumstick bone
    circle(188, 868, 11, (238, 228, 205))
    circle(204, 862, 11, (238, 228, 205))
    ellipse(228, 918, 34, 20, (166, 96, 44))         # drumstick meat, bitten
    ellipse(214, 908, 12, 8, CREAM)
    # an overturned gravy boat and a trail of peas fleeing the scene
    ellipse(880, 905, 44, 20, (225, 225, 230))
    ellipse(880, 892, 30, 10, (200, 200, 208))
    ellipse(838, 918, 40, 9, (110, 58, 28))
    for (x, y) in [(790, 860), (812, 838), (845, 852), (770, 890),
                   (858, 822), (905, 845), (928, 872)]:
        circle(x, y, 8, (96, 158, 74))
    # a bite taken out of the turkey still on the table
    ellipse(742, 414, 16, 11, (225, 225, 230))


def main():
    scene()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    save(path)
    assert os.path.getsize(path) <= 1_048_576, "PNG over the 1 MiB gate"


if __name__ == "__main__":
    main()
