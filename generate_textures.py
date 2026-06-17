import os
import random
from PIL import Image

def create_texture(color_base, noise_range=20):
    img = Image.new('RGB', (16, 16))
    pixels = img.load()
    for x in range(16):
        for y in range(16):
            # Add some noise to the base color
            r = max(0, min(255, color_base[0] + random.randint(-noise_range, noise_range)))
            g = max(0, min(255, color_base[1] + random.randint(-noise_range, noise_range)))
            b = max(0, min(255, color_base[2] + random.randint(-noise_range, noise_range)))
            pixels[x, y] = (r, g, b)
    return img

def create_grass_side(dirt_color, grass_color):
    img = Image.new('RGB', (16, 16))
    pixels = img.load()
    for x in range(16):
        for y in range(16):
            if y < 4: # Top 4 pixels are grass
                color_base = grass_color
            elif y < 6 and random.random() > 0.5: # Transition
                color_base = grass_color
            else:
                color_base = dirt_color
            
            r = max(0, min(255, color_base[0] + random.randint(-15, 15)))
            g = max(0, min(255, color_base[1] + random.randint(-15, 15)))
            b = max(0, min(255, color_base[2] + random.randint(-15, 15)))
            pixels[x, y] = (r, g, b)
    return img

# Colors (Minecraft-inspired but generic)
DIRT = (110, 80, 50)
STONE = (130, 130, 130)
GRASS = (90, 160, 60)

os.makedirs('textures', exist_ok=True)

# Generate
create_texture(DIRT).save('textures/grass_bottom.png')
create_texture(GRASS).save('textures/grass_top.png')
create_grass_side(DIRT, GRASS).save('textures/grass_side.png')
create_texture(DIRT).save('textures/dirt.png')
create_texture(STONE).save('textures/stone.png')

print("Textures generated in 'textures/' folder.")
