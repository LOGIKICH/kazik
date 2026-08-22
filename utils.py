import random
from PIL import Image, ImageDraw, ImageTk

def create_gradient_background(width, height):
    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    for y in range(height):
        r = int(10 + (180 - 10) * y / height)
        g = int(10 + (150 - 10) * y / height)
        b = int(10 + (50 - 10) * y / height)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    for _ in range(int(width * height / 2000)):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(1, 3)
        brightness = random.randint(200, 255)
        draw.ellipse((x, y, x + size, y + size), 
                    fill=(brightness, brightness - 30, 0))

    return ImageTk.PhotoImage(img)

def format_money(amount):
    return f"{amount:,} $"