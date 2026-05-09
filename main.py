from PIL import Image, ImageDraw, ImageFont
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Canvas
width = 1800
height = 800

# Colors
dark_pink = (255, 20, 147)
green = (0, 153, 51)

# Create image
img = Image.new("RGB", (width, height), dark_pink)
draw = ImageDraw.Draw(img)

# ==========================
# FONT
# ==========================
try:
    font = ImageFont.truetype("arialbd.ttf", 220)
except:
    font = ImageFont.load_default()

# ==========================
# PIZZA 🍕
# ==========================
draw.polygon(
    [(160, 180), (300, 470), (30, 470)],
    fill=(255, 220, 120),
    outline="black"
)

draw.arc(
    (20, 150, 300, 270),
    start=0,
    end=180,
    fill=(255, 140, 0),
    width=20
)

for pos in [(100, 260), (80, 340), (170, 340)]:
    draw.ellipse(
        (pos[0], pos[1], pos[0]+35, pos[1]+35),
        fill="red"
    )

# ==========================
# BURGER 🍔 (Pizza ke baad)
# ==========================
bx = 330
by = 270

# Top bun
draw.arc(
    (bx, by, bx+220, by+120),
    start=180,
    end=360,
    fill=(255, 204, 102),
    width=25
)

# Cheese
draw.rectangle(
    (bx+40, by+95, bx+180, by+115),
    fill=(255, 200, 0)
)

# Lettuce
draw.line(
    (bx+20, by+105, bx+200, by+105),
    fill="green",
    width=10
)

# Patty
draw.rectangle(
    (bx+20, by+115, bx+200, by+150),
    fill=(90, 45, 0)
)

# Bottom bun
draw.rectangle(
    (bx+20, by+150, bx+200, by+175),
    fill=(255, 204, 102)
)

# ==========================
# ZOMATO TEXT
# ==========================
text = "zomato"

bbox = draw.textbbox((0, 0), text, font=font)
text_width = bbox[2] - bbox[0]

x = 650
y = 240

draw.text(
    (x, y),
    text,
    fill=green,
    font=font
)

# ==========================
# CAMPA COLA 🥤
# ==========================
cx = 1450
cy = 220

draw.rounded_rectangle(
    (cx, cy, cx+90, cy+220),
    radius=20,
    fill=(220, 0, 0),
    outline="white",
    width=3
)

draw.rectangle(
    (cx+25, cy-20, cx+65, cy),
    fill="white"
)

draw.rectangle(
    (cx+15, cy+80, cx+75, cy+120),
    fill="white"
)

draw.text(
    (cx+35, cy+90),
    "C",
    fill="red"
)

# ==========================
# SAVE JPG
# ==========================
file_path = "output/zomato_food_logo.jpg"

img.save(file_path, "JPEG", quality=100)

print(f"JPG Logo saved at: {file_path}")