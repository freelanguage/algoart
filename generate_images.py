
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import math
import random
import os

output_dir = '/a0/usr/projects/costa_costa/gallery_images'
random.seed(123)
np.random.seed(123)
WIDTH, HEIGHT = 800, 600

def save_image(img, name, idx):
    filename = f'{idx:02d}_{name}.png'
    filepath = os.path.join(output_dir, filename)
    img.save(filepath)
    print(f'Created: {filename}')

# 13. Circle Packing
def circle_packing():
    img = Image.new('RGB', (WIDTH, HEIGHT), (15, 15, 25))
    draw = ImageDraw.Draw(img)
    circles = []
    for _ in range(300):
        for attempt in range(50):
            x = random.randint(20, WIDTH - 20)
            y = random.randint(20, HEIGHT - 20)
            r = random.randint(8, 50)
            valid = True
            for cx, cy, cr in circles:
                dist = math.sqrt((x - cx)**2 + (y - cy)**2)
                if dist < r + cr + 3:
                    valid = False
                    break
            if valid and x - r > 0 and x + r < WIDTH and y - r > 0 and y + r < HEIGHT:
                circles.append((x, y, r))
                color = (random.randint(100, 255), random.randint(100, 255), random.randint(150, 255))
                draw.ellipse([x-r, y-r, x+r, y+r], fill=color, outline=(255, 255, 255))
                break
    return img

# 14. Matrix Rain
def digital_rain():
    img = Image.new('RGB', (WIDTH, HEIGHT), (0, 5, 0))
    draw = ImageDraw.Draw(img)
    for x in range(0, WIDTH, 14):
        drop_len = random.randint(HEIGHT//4, HEIGHT)
        start_y = random.randint(-HEIGHT//2, HEIGHT//2)
        for y in range(start_y, start_y + drop_len, 15):
            if 0 <= y < HEIGHT:
                intensity = int(255 * (1 - abs(y - start_y) / drop_len))
                char = chr(random.randint(33, 126))
                draw.text((x, y), char, fill=(0, intensity, 0))
    return img

# 15. Mosaic Squares
def mosaic_squares():
    img = Image.new('RGB', (WIDTH, HEIGHT), (0, 0, 0))
    draw = ImageDraw.Draw(img)
    size = 25
    for y in range(0, HEIGHT, size):
        for x in range(0, WIDTH, size):
            base_r = int(128 + 127 * math.sin(x / 100))
            base_g = int(128 + 127 * math.sin(y / 80))
            base_b = int(128 + 127 * math.sin((x + y) / 120))
            draw.rectangle([x, y, x + size - 2, y + size - 2], fill=(base_r, base_g, base_b))
    return img

# 16. Nebula Cloud
def nebula_cloud():
    arr = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    for _ in range(15):
        cx, cy = random.randint(0, WIDTH), random.randint(0, HEIGHT)
        color = [random.randint(100, 255), random.randint(50, 200), random.randint(150, 255)]
        radius = random.randint(100, 300)
        for y in range(max(0, cy-radius), min(HEIGHT, cy+radius)):
            for x in range(max(0, cx-radius), min(WIDTH, cx+radius)):
                dist = math.sqrt((x-cx)**2 + (y-cy)**2)
                if dist < radius:
                    intensity = (1 - dist/radius) ** 2 * 0.4
                    for c in range(3):
                        arr[y, x, c] = min(255, arr[y, x, c] + int(color[c] * intensity))
    return Image.fromarray(arr)

# 17. Hexagonal Grid
def hexagonal_grid():
    img = Image.new('RGB', (WIDTH, HEIGHT), (20, 25, 40))
    draw = ImageDraw.Draw(img)
    hex_size = 35
    for row in range(-1, HEIGHT // int(hex_size * 1.5) + 2):
        for col in range(-1, WIDTH // int(hex_size * 1.732) + 2):
            x = col * hex_size * 1.732 + (row % 2) * hex_size * 0.866
            y = row * hex_size * 1.5
            points = []
            for i in range(6):
                angle = math.pi / 6 + i * math.pi / 3
                px = x + hex_size * math.cos(angle)
                py = y + hex_size * math.sin(angle)
                points.append((px, py))
            hue_shift = (row * 20 + col * 15) % 360
            r = int(128 + 127 * math.sin(math.radians(hue_shift)))
            g = int(128 + 127 * math.sin(math.radians(hue_shift + 120)))
            b = int(128 + 127 * math.sin(math.radians(hue_shift + 240)))
            draw.polygon(points, fill=(r, g, b), outline=(255, 255, 255))
    return img

# 18. Electric Field Lines
def electric_field():
    img = Image.new('RGB', (WIDTH, HEIGHT), (5, 5, 20))
    draw = ImageDraw.Draw(img)
    charges = [(200, 300, 1), (600, 300, -1), (400, 150, 0.5)]
    for start_angle in range(0, 360, 12):
        for charge in charges:
            if charge[2] > 0:
                x = charge[0] + 20 * math.cos(math.radians(start_angle))
                y = charge[1] + 20 * math.sin(math.radians(start_angle))
                path = [(x, y)]
                for _ in range(200):
                    ex, ey = 0, 0
                    for cx, cy, q in charges:
                        dx, dy = x - cx, y - cy
                        dist = max(10, math.sqrt(dx*dx + dy*dy))
                        ex += q * dx / (dist ** 3)
                        ey += q * dy / (dist ** 3)
                    mag = math.sqrt(ex*ex + ey*ey)
                    if mag < 0.0001: break
                    x += 5 * ex / mag
                    y += 5 * ey / mag
                    if x < 0 or x > WIDTH or y < 0 or y > HEIGHT: break
                    path.append((x, y))
                if len(path) > 1:
                    draw.line(path, fill=(100, 150, 255), width=1)
    return img

# 19. Sunburst Pattern
def sunburst():
    img = Image.new('RGB', (WIDTH, HEIGHT), (255, 200, 50))
    draw = ImageDraw.Draw(img)
    cx, cy = WIDTH // 2, HEIGHT // 2
    for i in range(0, 360, 10):
        angle1 = math.radians(i)
        angle2 = math.radians(i + 5)
        r = max(WIDTH, HEIGHT)
        points = [(cx, cy),
                  (cx + r * math.cos(angle1), cy + r * math.sin(angle1)),
                  (cx + r * math.cos(angle2), cy + r * math.sin(angle2))]
        color = (255, 180, 30) if (i // 10) % 2 == 0 else (255, 220, 100)
        draw.polygon(points, fill=color)
    draw.ellipse([cx-80, cy-80, cx+80, cy+80], fill=(255, 240, 150))
    return img

# 20. Abstract Flow
def abstract_flow():
    arr = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)
    for y in range(HEIGHT):
        for x in range(WIDTH):
            nx = x / WIDTH - 0.5
            ny = y / HEIGHT - 0.5
            val = math.sin(nx * 10 + math.sin(ny * 15) * 3) * math.cos(ny * 8 + math.cos(nx * 12) * 2)
            val = (val + 1) / 2
            r = int(val * 200 + 55)
            g = int((1 - val) * 150 + 50)
            b = int(math.sin(val * math.pi) * 200 + 55)
            arr[y, x] = [r, g, b]
    return Image.fromarray(arr)

# 21. Starfield
def starfield():
    img = Image.new('RGB', (WIDTH, HEIGHT), (5, 5, 15))
    draw = ImageDraw.Draw(img)
    for _ in range(500):
        x, y = random.randint(0, WIDTH), random.randint(0, HEIGHT)
        brightness = random.randint(100, 200)
        draw.point((x, y), fill=(brightness, brightness, brightness))
    for _ in range(100):
        x, y = random.randint(0, WIDTH), random.randint(0, HEIGHT)
        brightness = random.randint(180, 255)
        tint = random.choice([(brightness, brightness, brightness), 
                               (brightness, brightness-30, brightness-60),
                               (brightness-40, brightness-20, brightness)])
        draw.ellipse([x-1, y-1, x+1, y+1], fill=tint)
    for _ in range(20):
        x, y = random.randint(20, WIDTH-20), random.randint(20, HEIGHT-20)
        for r in range(8, 0, -1):
            intensity = int(255 * (1 - r/8) ** 2)
            draw.ellipse([x-r, y-r, x+r, y+r], fill=(intensity, intensity, int(intensity*0.95)))
    return img

print('Creating images 13-21...')
save_image(circle_packing(), 'bubble_universe', 13)
save_image(digital_rain(), 'matrix_rain', 14)
save_image(mosaic_squares(), 'pixel_harmony', 15)
save_image(nebula_cloud(), 'cosmic_nebula', 16)
save_image(hexagonal_grid(), 'hex_spectrum', 17)
save_image(electric_field(), 'field_lines', 18)
save_image(sunburst(), 'solar_radiance', 19)
save_image(abstract_flow(), 'liquid_dreams', 20)
save_image(starfield(), 'infinite_cosmos', 21)
print('\nAll images 13-21 generated!')
