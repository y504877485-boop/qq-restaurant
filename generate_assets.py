from PIL import Image, ImageDraw
import os

def create_isometric_tile(color, width=64, height=32):
    # Create a diamond shape for the floor
    img = Image.new('RGBA', (width, height * 2), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # Top face (diamond)
    points = [(width//2, 0), (width, height//2), (width//2, height), (0, height//2)]
    draw.polygon(points, fill=color, outline=(0,0,0,50))
    # Side face (thickness) - for 3D effect
    thickness = 10
    draw.polygon([(0, height//2), (width//2, height), (width//2, height+thickness), (0, height//2+thickness)], fill=(max(0, color[0]-30), max(0, color[1]-30), max(0, color[2]-30)))
    draw.polygon([(width//2, height), (width, height//2), (width, height//2+thickness), (width//2, height+thickness)], fill=(max(0, color[0]-50), max(0, color[1]-50), max(0, color[2]-50)))
    return img

def create_character(role, color, width=40, height=60):
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Body
    draw.ellipse([(5, 20), (35, 55)], fill=color, outline='black')
    
    # Head
    skin_color = (255, 224, 189)
    draw.ellipse([(5, 0), (35, 30)], fill=skin_color, outline='black')
    
    # Eyes
    draw.ellipse([(12, 10), (16, 14)], fill='black')
    draw.ellipse([(24, 10), (28, 14)], fill='black')
    
    if role == 'chef':
        # Chef Hat
        draw.rectangle([(10, -5), (30, 5)], fill='white', outline='#ddd')
        draw.ellipse([(8, -10), (32, 5)], fill='white', outline='#ddd')
    elif role == 'waiter':
        # Apron
        draw.rectangle([(10, 30), (30, 50)], fill='white', outline='#ddd')
        
    return img

def create_furniture(type, width=64, height=64):
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    if type == 'table':
        # Table top
        draw.ellipse([(10, 20), (54, 40)], fill=(139, 69, 19), outline='black')
        # Leg
        draw.rectangle([(28, 40), (36, 60)], fill=(101, 67, 33))
        # Base
        draw.ellipse([(20, 55), (44, 64)], fill=(101, 67, 33))
        # Cloth
        draw.ellipse([(15, 22), (49, 38)], fill='white')
        
    elif type == 'stove':
        # Box shape
        draw.polygon([(0, 20), (32, 40), (32, 64), (0, 44)], fill=(100, 100, 100)) # Left side
        draw.polygon([(32, 40), (64, 20), (64, 44), (32, 64)], fill=(80, 80, 80)) # Right side
        draw.polygon([(0, 20), (32, 0), (64, 20), (32, 40)], fill=(150, 150, 150)) # Top
        # Burner
        draw.ellipse([(20, 15), (44, 25)], fill='black')
        draw.ellipse([(22, 17), (42, 23)], fill='red') # Fire

    return img

# Generate Assets
output_dir = r"D:\ai\qq-restaurant\assets"

# 1. Floor Tiles
tile = create_isometric_tile((255, 235, 205)) # Beige
tile.save(os.path.join(output_dir, "tile.png"))

# 2. Characters
chef = create_character('chef', (255, 255, 255))
chef.save(os.path.join(output_dir, "chef.png"))

waiter = create_character('waiter', (255, 100, 100)) # Red uniform
waiter.save(os.path.join(output_dir, "waiter.png"))

customer = create_character('customer', (100, 149, 237)) # Blue shirt
customer.save(os.path.join(output_dir, "customer.png"))

# 3. Furniture
table = create_furniture('table')
table.save(os.path.join(output_dir, "table.png"))

stove = create_furniture('stove')
stove.save(os.path.join(output_dir, "stove.png"))

# 4. Food (Simple Bubble)
food = Image.new('RGBA', (32, 32), (0,0,0,0))
d = ImageDraw.Draw(food)
d.ellipse([(5,5), (27,27)], fill='gold', outline='orange')
d.text((10,8), "🍗", fill='brown')
food.save(os.path.join(output_dir, "food.png"))

print("Assets generated successfully!")
