"""A cat secretly running a Christmas bakery at night. Pure-stdlib PNG."""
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


CAT = (232, 138, 52)
CAT_D = (196, 104, 34)
CREAM = (250, 236, 210)


def star(cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    poly(pts, color)


def scene():
    fill((38, 34, 62))                                # night walls
    rect(0, 760, S, S, (52, 36, 30))                  # floor
    # window with moon and snow, top left: the secret hour
    rect(60, 70, 330, 360, (24, 30, 66))
    rect(60, 70, 330, 360, (24, 30, 66))
    for (x, y) in [(110, 130), (250, 110), (300, 200), (140, 260),
                   (90, 320), (270, 300), (190, 170)]:
        circle(x, y, 4, (235, 240, 255))
    circle(255, 150, 42, (240, 238, 205))
    circle(238, 138, 36, (24, 30, 66))
    rect(60, 70, 330, 84, (96, 66, 44))
    rect(60, 346, 330, 360, (96, 66, 44))
    rect(60, 70, 74, 360, (96, 66, 44))
    rect(316, 70, 330, 360, (96, 66, 44))
    rect(0, 372, S, 392, (70, 48, 34))                # shelf line
    # string lights under the shelf
    for i in range(11):
        x = 60 + i * 92
        y = 420 + int(18 * math.sin(i * 0.9))
        line(x, 394, x, y - 8, 3, (20, 18, 30))
        circle(x, y, 11, [(232, 90, 80), (240, 190, 90),
                          (110, 200, 130), (120, 160, 240)][i % 4])
    # oven, right: brick body, glowing door, chimney of steam
    rect(690, 470, 990, 780, (122, 62, 48))
    for yy in range(500, 780, 46):
        line(690, yy, 990, yy, 4, (100, 48, 38))
    ellipse(840, 640, 105, 88, (52, 36, 30))
    ellipse(840, 648, 82, 64, (255, 138, 40))
    ellipse(840, 662, 58, 40, (255, 196, 84))
    for fx in (800, 840, 880):
        poly([(fx - 12, 700), (fx + 12, 700), (fx, 640)], (255, 110, 40))
    rect(812, 452, 868, 500, (80, 60, 52))
    for sx in (822, 846, 868):
        for sy in (392, 366, 342):
            circle(sx + (sy % 3) * 3, sy, 9, (235, 235, 240), 0.55)
    # counter across the middle
    rect(60, 700, 700, 740, (168, 118, 74))
    rect(60, 740, 700, 940, (128, 86, 52))
    for yy in (790, 850):
        line(60, yy, 700, yy, 5, (104, 68, 40))
    # flour dust and paw prints on the counter
    ellipse(180, 724, 90, 12, (245, 240, 228), 0.0, 0.7)
    ellipse(560, 728, 70, 10, (245, 240, 228), 0.0, 0.6)
    for (x, y) in [(250, 722), (300, 730), (352, 720)]:
        ellipse(x, y, 9, 11, (210, 196, 175), 0.3, 0.9)
        for dx in (-8, 0, 8):
            circle(x + dx, y - 12, 3.5, (210, 196, 175), 0.9)
    # tray of star cookies and cupcakes on the counter
    rect(90, 668, 330, 692, (150, 150, 158))
    for (x, y) in [(130, 678), (180, 672), (232, 680), (282, 674)]:
        star(x, y, 17, (226, 178, 106))
        circle(x, y, 4, (200, 60, 60))
    for x in (420, 490, 560, 630):
        poly([(x - 20, 700), (x + 20, 700), (x + 13, 668), (x - 13, 668)],
             (196, 90, 110))
        circle(x, 656, 19, (250, 240, 235))
        circle(x, 640, 7, (208, 44, 52))
    # the cat, standing on a stool behind the counter, caught mid-shift
    rect(330, 640, 470, 700, (96, 66, 44))             # stool top
    rect(352, 700, 372, 762, (80, 54, 34))
    rect(428, 700, 448, 762, (80, 54, 34))
    ellipse(400, 600, 86, 78, CAT)                    # body
    rect(322, 596, 478, 640, (214, 52, 56))           # apron band? body scarf
    ellipse(400, 622, 62, 44, CREAM)                  # apron front
    line(478, 560, 560, 640, 20, CAT)                 # tail up, busy
    line(560, 640, 596, 560, 16, CAT)
    circle(598, 552, 13, CAT_D)
    circle(400, 452, 92, CAT)                         # head
    poly([(326, 402), (306, 292), (388, 356)], CAT)   # ears
    poly([(474, 402), (494, 292), (412, 356)], CAT)
    poly([(334, 388), (322, 322), (372, 362)], (244, 190, 150))
    poly([(466, 388), (478, 322), (428, 362)], (244, 190, 150))
    for sgn in (-1, 1):                               # stripes
        line(400 + sgn * 40, 372, 400 + sgn * 46, 398, 7, CAT_D)
    line(400, 366, 400, 392, 7, CAT_D)
    # chef hat
    ellipse(400, 330, 74, 30, (250, 250, 252))
    circle(362, 300, 34, (250, 250, 252))
    circle(404, 288, 40, (250, 250, 252))
    circle(444, 302, 32, (250, 250, 252))
    rect(338, 322, 462, 348, (238, 238, 244))
    # wide caught-in-the-act eyes, looking straight at the viewer
    for sgn in (-1, 1):
        ellipse(400 + sgn * 38, 452, 17, 21, (250, 250, 246))
        circle(400 + sgn * 38, 456, 9, (28, 40, 26))
        circle(400 + sgn * 38 + 3, 450, 3, (255, 255, 255))
    ellipse(400, 486, 11, 8, (216, 110, 120))         # nose
    line(400, 494, 400, 504, 3, (150, 80, 70))
    line(389, 506, 378, 514, 3, (150, 80, 70))
    line(411, 506, 422, 514, 3, (150, 80, 70))
    for sgn in (-1, 1):                               # whiskers
        for dy in (-6, 4, 14):
            line(400 + sgn * 58, 486 + dy, 400 + sgn * 118, 478 + dy * 2,
                 2.5, (240, 236, 226), 0.8)
    # one paw holds a tray of gingerbread cats up high
    line(330, 570, 238, 478, 19, CAT)
    rect(110, 428, 310, 452, (150, 150, 158))
    for x in (155, 212, 268):
        circle(x, 412, 14, (176, 116, 62))
        poly([(x - 12, 404), (x - 17, 386), (x - 2, 396)], (176, 116, 62))
        poly([(x + 12, 404), (x + 17, 386), (x + 2, 396)], (176, 116, 62))
        circle(x - 4, 410, 2.5, (60, 40, 26))
        circle(x + 4, 410, 2.5, (60, 40, 26))
    # a tipped flour sack spilling on the counter's right end
    poly([(648, 740), (700, 740), (692, 668), (656, 668)], (226, 214, 190))
    ellipse(668, 736, 34, 9, (246, 242, 232))
    ellipse(636, 744, 18, 6, (246, 242, 232), 0.0, 0.8)
    # other paw presses a rolling pin over dough
    line(472, 572, 548, 664, 19, CAT)
    line(520, 690, 640, 660, 17, (206, 164, 110))
    circle(520, 690, 12, (170, 128, 78))
    circle(640, 660, 12, (170, 128, 78))
    ellipse(580, 706, 62, 13, (246, 228, 192))
    star(580, 704, 13, (210, 170, 105))


def main():
    scene()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    save(path)
    assert os.path.getsize(path) <= 1_048_576, "PNG over the 1 MiB gate"


if __name__ == "__main__":
    main()
