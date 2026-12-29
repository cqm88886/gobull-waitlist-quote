from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1600, 900
img = Image.new("RGB", (W, H), (6, 24, 18))
d = ImageDraw.Draw(img, "RGBA")

# background grid
for x in range(0, W, 80):
    d.line([(x, 0), (x, H)], fill=(20, 60, 45, 90), width=1)
for y in range(0, H, 80):
    d.line([(0, y), (W, y)], fill=(20, 60, 45, 90), width=1)

# rising chart line with glow
pts = [(90, 720), (360, 640), (560, 670), (820, 470), (1080, 500), (1330, 280), (1500, 190)]
for wdt, col in [(26, (0, 255, 170, 60)), (12, (0, 255, 170, 255))]:
    d.line(pts, fill=col, width=wdt, joint="curve")
for (x, y) in pts:
    d.ellipse([x-14, y-14, x+14, y+14], fill=(230, 255, 245, 255), outline=(0, 200, 140, 255), width=5)
# arrow head
d.polygon([(1500, 190), (1425, 195), (1470, 260)], fill=(0, 255, 170, 255))

# simple geometric bull head (horns + head) top-right area
cx, cy = 1240, 300
d.arc([cx-230, cy-170, cx-30, cy+30], start=200, end=340, fill=(255, 210, 90, 255), width=26)
d.arc([cx+30, cy-170, cx+230, cy+30], start=200, end=340, fill=(255, 210, 90, 255), width=26)
d.polygon([(cx-130, cy-90), (cx+130, cy-90), (cx+80, cy+150), (cx, cy+210), (cx-80, cy+150)],
          fill=(10, 45, 34, 255), outline=(0, 255, 170, 255), width=6)
d.ellipse([cx-75, cy-10, cx-35, cy+30], fill=(255, 210, 90, 255))
d.ellipse([cx+35, cy-10, cx+75, cy+30], fill=(255, 210, 90, 255))
d.ellipse([cx-45, cy+115, cx-15, cy+145], fill=(0, 255, 170, 255))
d.ellipse([cx+15, cy+115, cx+45, cy+145], fill=(0, 255, 170, 255))

def font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

d.text((90, 90), "GoBull.ai", font=font(120), fill=(255, 255, 255, 255))
d.text((95, 230), "WAITLIST OPEN", font=font(72), fill=(0, 255, 170, 255))
d.text((95, 330), "Early means something.", font=font(52, bold=False), fill=(210, 240, 225, 255))
d.rounded_rectangle([95, 430, 560, 520], radius=45, fill=(0, 200, 140, 255))
d.text((140, 452), "Join at gobull.ai", font=font(44), fill=(4, 30, 22, 255))

out = os.path.expanduser("~/workspace/gobull-entry/gobull-waitlist.png")
img.save(out)
print(out, img.size)
