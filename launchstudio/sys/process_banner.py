#!/usr/bin/env python3
"""
process_banner.py
-----------------
Takes a raw generated image and an article markdown path:
1. Extracts Title and Keywords from frontmatter.
2. Crops and resizes to 1024x576 PNG (16:9).
3. Geotags with Amsterdam HQ coordinates (52.366841, 4.887593) and embeds Title/Keywords.
"""

import os
import sys
import re
from PIL import Image

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from manifera.sys.upload_to_wordpress import geotag_image_file, DEFAULT_COMPANY_LATITUDE, DEFAULT_COMPANY_LONGITUDE

def crop_and_resize(img, target_width=1024, target_height=576):
    width, height = img.size
    target_ratio = target_width / target_height
    current_ratio = width / height

    if current_ratio > target_ratio:
        new_width = int(height * target_ratio)
        left = (width - new_width) // 2
        img = img.crop((left, 0, left + new_width, height))
    else:
        new_height = int(width / target_ratio)
        top = (height - new_height) // 2
        img = img.crop((0, top, width, top + new_height))

    return img.resize((target_width, target_height), Image.Resampling.LANCZOS)

def process_banner(raw_img_path, article_path):
    if not os.path.exists(raw_img_path):
        raise FileNotFoundError(f"Raw image not found: {raw_img_path}")
    if not os.path.exists(article_path):
        raise FileNotFoundError(f"Article not found: {article_path}")

    with open(article_path, "r", encoding="utf-8") as f:
        content = f.read()

    title_match = re.search(r"Title:\s*\"([^\"]+)\"", content)
    kw_match = re.search(r"Keywords:\s*([^\n]+)", content)

    title = title_match.group(1).strip() if title_match else os.path.basename(article_path).replace(".md", "")
    keywords = kw_match.group(1).strip() if kw_match else "LaunchStudio, Manifera"

    target_png = os.path.splitext(article_path)[0] + "_pic.png"

    print(f"[*] Processing: {raw_img_path} -> {target_png}")
    print(f"[*] Title: {title}")
    print(f"[*] Keywords: {keywords}")

    # Open image, convert to RGB, crop & resize
    with Image.open(raw_img_path) as img:
        img_rgb = img.convert("RGB")
        processed = crop_and_resize(img_rgb, 1024, 576)
        processed.save(target_png, "PNG", optimize=True)

    # Apply geotagging and EXIF/PNG metadata
    geotag_image_file(target_png, title, keywords)
    print(f"[+] Successfully saved and geotagged: {target_png} ({os.path.getsize(target_png)} bytes)")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: process_banner.py <raw_img_path> <article_path>")
        sys.exit(1)
    process_banner(sys.argv[1], sys.argv[2])
