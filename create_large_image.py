#!/usr/bin/env -S uv run --script
#
# /// script
# dependencies = ["Pillow"]
# ///
"""Create a large image that exceeds Bedrock limit."""

from PIL import Image, ImageDraw
import random
from pathlib import Path

test_dir = Path("test_images")
test_dir.mkdir(exist_ok=True)

print("Creating LARGE test image that exceeds 3.75 MB...")

# Create a very large, complex image
large = Image.new('RGB', (3000, 2500), color='white')
draw = ImageDraw.Draw(large)

# Add lots of complex patterns to make it less compressible
random.seed(42)
for i in range(0, 3000, 5):
    for j in range(0, 2500, 5):
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        draw.point((i, j), fill=color)

# Add some text-like patterns (simulating a code screenshot)
for y in range(50, 2400, 30):
    draw.rectangle([100, y, 2800, y+20], fill='white')
    for x in range(120, 2800, 10):
        if random.random() > 0.3:
            color = (random.randint(0, 100), random.randint(0, 100), random.randint(0, 100))
            draw.rectangle([x, y+2, x+8, y+18], fill=color)

large_path = test_dir / "very_large.jpg"
large.save(large_path, quality=95)
size = large_path.stat().st_size

print(f"✓ Created: {large_path}")
print(f"  Size: {size:,} bytes ({size/1024/1024:.2f} MB)")
print(f"  Bedrock limit: 3,932,160 bytes (3.75 MB)")
print(f"  Status: {'⚠️  EXCEEDS LIMIT' if size > 3932160 else '✓ WITHIN LIMIT'}")

# Also create a PNG that's large
print("\nCreating LARGE PNG...")
png = Image.new('RGB', (2500, 2000), color='white')
draw = ImageDraw.Draw(png)
for i in range(0, 2500, 20):
    for j in range(0, 2000, 20):
        color = ((i*j) % 256, (i+j) % 256, (i-j) % 256)
        draw.ellipse([i, j, i+15, j+15], fill=color)

png_path = test_dir / "large.png"
png.save(png_path, optimize=True)
png_size = png_path.stat().st_size

print(f"✓ Created: {png_path}")
print(f"  Size: {png_size:,} bytes ({png_size/1024/1024:.2f} MB)")
print(f"  Status: {'⚠️  EXCEEDS LIMIT' if png_size > 3932160 else '✓ WITHIN LIMIT'}")

print("\n✅ Test images ready for recover.py testing!")


