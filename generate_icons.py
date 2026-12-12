from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size, filename, background_color=(74, 144, 226), has_background=True):
    """Create a professional accounting app icon"""
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0) if not has_background else background_color + (255,))
    draw = ImageDraw.Draw(img)
    
    center = size // 2
    
    # Draw wallet shape (rounded rectangle)
    wallet_width = int(size * 0.5)
    wallet_height = int(size * 0.35)
    wallet_left = center - wallet_width // 2
    wallet_top = center - wallet_height // 2 + int(size * 0.05)
    
    # Wallet body
    draw.rounded_rectangle(
        [wallet_left, wallet_top, wallet_left + wallet_width, wallet_top + wallet_height],
        radius=int(size * 0.05),
        fill=(255, 255, 255, 255) if has_background else (74, 144, 226, 255),
        outline=None
    )
    
    # Wallet flap/detail line
    flap_y = wallet_top + wallet_height // 3
    draw.line(
        [(wallet_left + int(size * 0.08), flap_y), (wallet_left + wallet_width - int(size * 0.08), flap_y)],
        fill=(200, 220, 240, 255) if has_background else (255, 255, 255, 255),
        width=max(2, int(size * 0.02))
    )
    
    # Coin circle
    coin_radius = int(size * 0.12)
    coin_center_x = wallet_left + wallet_width - int(size * 0.15)
    coin_center_y = wallet_top + wallet_height // 2 + int(size * 0.03)
    
    # Gold coin
    draw.ellipse(
        [coin_center_x - coin_radius, coin_center_y - coin_radius,
         coin_center_x + coin_radius, coin_center_y + coin_radius],
        fill=(255, 193, 7, 255),
        outline=(218, 165, 32, 255),
        width=2
    )
    
    # Yen symbol
    try:
        font_size = max(12, int(size * 0.18))
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
    
    yen_text = "¥"
    if has_background:
        text_color = (255, 255, 255, 255)
        text_pos = (center - int(size * 0.08), int(size * 0.1))
    else:
        text_color = (74, 144, 226, 255)
        text_pos = (center - int(size * 0.08), int(size * 0.08))
    
    bbox = draw.textbbox((0, 0), yen_text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    text_pos = ((size - text_width) // 2, int(size * 0.08))
    
    draw.text(text_pos, yen_text, fill=text_color, font=font)
    
    img.save(f'assets/{filename}', 'PNG')
    print(f'Created {filename} ({size}x{size})')

# Create all icons with proper sizes
create_icon(1024, 'icon.png', background_color=(74, 144, 226), has_background=True)
create_icon(1024, 'adaptive-icon.png', background_color=None, has_background=False)
create_icon(1284, 'splash.png', background_color=(240, 244, 255), has_background=True)
create_icon(48, 'favicon.png', background_color=(74, 144, 226), has_background=True)

print('All icons generated successfully!')
