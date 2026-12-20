"""Regenerates all icons from logo.svg (or logo.png if present). Run: python3 make-icons.py
To change the logo: replace logo.svg (square, any size) or drop a square logo.png, then run this."""
import os, io
from PIL import Image
def load(size):
    if os.path.exists('logo.png'):
        return Image.open('logo.png').convert('RGBA').resize((size, size), Image.LANCZOS)
    import cairosvg
    return Image.open(io.BytesIO(cairosvg.svg2png(url='logo.svg', output_width=size, output_height=size))).convert('RGBA')
for name, size in [('icon-192.png',192),('icon-512.png',512),('apple-touch-icon.png',180)]:
    load(size).save(name)
# maskable: logo at 70% on solid green so Android cropping never cuts it
bg = Image.new('RGBA',(512,512),(46,125,50,255)); l = load(358); bg.paste(l,(77,77),l); bg.save('icon-maskable-512.png')
print('icons done')
