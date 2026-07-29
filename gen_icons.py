from PIL import Image, ImageDraw

BG = (17, 19, 24, 255)      # #111318
AMBER = (230, 169, 46, 255) # #e6a92e

def rounded_bg(size, radius_ratio=0.22):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(size * radius_ratio)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=BG)
    return img, d

def bolt_path(size, scale=1.0, cx=None, cy=None):
    # Lightning bolt polygon, normalized to a 100x100 box, centered.
    pts = [
        (58, 8), (28, 56), (46, 56), (40, 92),
        (74, 42), (55, 42), (66, 8),
    ]
    if cx is None:
        cx = size / 2
    if cy is None:
        cy = size / 2
    box = 100.0
    s = (size * 0.62 * scale) / box
    ox = cx - (box * s) / 2
    oy = cy - (box * s) / 2
    return [(ox + x * s, oy + y * s) for x, y in pts]

def make_icon(path, size, maskable=False):
    img, d = rounded_bg(size, radius_ratio=0.0 if maskable else 0.22)
    if maskable:
        # full-bleed background, no rounded corners (mask handles shape),
        # content kept within the inner ~80% safe zone
        d.rectangle([0, 0, size - 1, size - 1], fill=BG)
        pts = bolt_path(size, scale=0.72)
    else:
        pts = bolt_path(size, scale=1.0)
    d.polygon(pts, fill=AMBER)
    img.save(path)

make_icon("icons/icon-192.png", 192, maskable=False)
make_icon("icons/icon-512.png", 512, maskable=False)
make_icon("icons/icon-maskable-192.png", 192, maskable=True)
make_icon("icons/icon-maskable-512.png", 512, maskable=True)
make_icon("icons/apple-touch-icon.png", 180, maskable=False)
print("done")
