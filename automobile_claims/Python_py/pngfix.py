"""
Run this script to convert all PNGs in the current directory and all subdirectories.
It converts all PNGs to standard 8-bit RGB format that pdfLaTeX can render.

Requirements: pip install Pillow

Usage:
    cd /path/to/your/project
    python fix_pngs.py
"""

from PIL import Image
import os
import shutil

# Find all PNG files in current directory and subdirectories
png_files = []
for root, dirs, files in os.walk('.'):
    for f in files:
        if f.lower().endswith('.png'):
            png_files.append(os.path.join(root, f))

if not png_files:
    print("No PNG files found in current directory or subdirectories.")
else:
    print(f"Found {len(png_files)} PNG files. Converting...")
    
    for fname in png_files:
        try:
            # Backup original
            backup = fname + '.bak'
            shutil.copy2(fname, backup)
            
            # Open and convert
            img = Image.open(fname)
            
            # Convert to RGBA first to handle transparency, then to RGB
            if img.mode in ('RGBA', 'LA', 'P'):
                # Paste onto white background to handle transparency
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                if img.mode in ('RGBA', 'LA'):
                    background.paste(img, mask=img.split()[-1])
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Save as standard PNG with maximum compatibility
            img.save(fname, 'PNG', optimize=False)
            print(f"  ✓ {fname} (mode was: {Image.open(backup).mode})")
            
            # Remove backup if successful
            os.remove(backup)
            
        except Exception as e:
            print(f"  ✗ {fname} FAILED: {e}")
            # Restore backup if it exists
            if os.path.exists(backup):
                shutil.copy2(backup, fname)
                os.remove(backup)
    
    print("\nDone! Now:")
    print("1. Delete all PNG files from Overleaf")
    print("2. Upload the converted PNG files")
    print("3. Recompile")