#!/usr/bin/env python3
"""
batch_upload_november.py
------------------------
Uploads articles 01 to 29 in manifera/2026/november-2026/
to WordPress (manifera.com) with full WAF safety, geotagged banners, Yoast SEO,
smart Manifera categories, inventory updating (marking ✅ in column 6 only),
and diary logging under 2026 -> Tháng 12 -> Ngày 02.
"""

import os
import sys
import glob
import time
import subprocess

sys.path.append(os.path.join(os.path.dirname(__file__)))
from upload_to_wordpress import (
    upload_post,
    parse_markdown_article,
    slugify_full_title,
)

NOV_DIR = "manifera/2026/november-2026"
INVENTORY_FILE = "manifera/content_inventory.md"
DIARY_FILE = "manifera/diary.md"


def update_inventory_stt(stt_num):
    if not os.path.isfile(INVENTORY_FILE):
        return False
    with open(INVENTORY_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    in_nov = False
    updated = False
    for i, line in enumerate(lines):
        if "## Tháng: November 2026" in line:
            in_nov = True
            continue
        if in_nov and line.startswith("## Tháng:"):
            break
        if (
            in_nov
            and line.strip().startswith("|")
            and not line.strip().startswith("| STT")
            and not line.strip().startswith("| ---")
        ):
            parts = line.split("|")
            if len(parts) >= 8:
                try:
                    cur_stt = int(parts[1].strip())
                    if cur_stt == stt_num:
                        # parts[6] is column "Đã Post lên"
                        parts[6] = " ✅             "
                        lines[i] = "|".join(parts)
                        updated = True
                        break
                except ValueError:
                    pass

    if updated:
        with open(INVENTORY_FILE, "w", encoding="utf-8") as f:
            f.writelines(lines)
    return updated


def add_diary_entry(stt_num, art_rel, title, slug, post_id, media_id, focus_kw):
    if not os.path.isfile(DIARY_FILE):
        return False
    with open(DIARY_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # Ensure ### Tháng 12 / #### Ngày 02 exists at top under ## 2026
    if "### Tháng 12" not in content:
        content = content.replace("## 2026\n", "## 2026\n\n### Tháng 12\n\n#### Ngày 02\n", 1)
    elif "#### Ngày 02" not in content.split("### Tháng 11")[0]:
        content = content.replace("### Tháng 12\n", "### Tháng 12\n\n#### Ngày 02\n", 1)

    entry = f"""
- **Đăng tải bài viết {stt_num:02d} (tháng 11/2026) lên website Manifera qua upload_to_wordpress.py**:
  - **Bài viết**: [`{art_rel}`](./{art_rel})
  - **Tiêu đề**: *{title}*
  - **Slug**: `{slug}`
  - **Pre-flight check**: Kiểm tra slug và tiêu đề với `status=any`. Không trùng lặp trên manifera.com.
  - **Chuẩn hóa nội dung**:
    - Tiêu đề FAQ: Chuẩn hóa `## FAQs`, đúng 5 FAQs theo quy định, nhãn `[Scenario: ...]`, 0 em dash / en dash.
  - **Thao tác kỹ thuật**:
    - Ảnh đại diện: Geotag tọa độ HQ Amsterdam (`52.366841, 4.887593`) kèm Title và Keywords vào EXIF. Upload media qua GitHub Raw URL: Attachment ID `{media_id}`.
    - Tạo bài viết: Post ID `{post_id}`, trạng thái Bản nháp (Draft), tự động phân loại danh mục chuyên môn và gắn tags từ keywords.
    - Yoast SEO: Focus Keyword `{focus_kw}`, Meta Description được đồng bộ đầy đủ.
  - **Trạng thái**: Bản nháp (Draft) tại https://www.manifera.com/?p={post_id}. Đã đánh dấu ✅ ở cột "Đã Post lên" trong `manifera/content_inventory.md`.
"""

    target = "#### Ngày 02\n"
    if target in content:
        content = content.replace(target, target + entry, 1)
        with open(DIARY_FILE, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    return False


def git_commit_push(msg):
    try:
        subprocess.run(["git", "add", INVENTORY_FILE, DIARY_FILE], check=True)
        diff = subprocess.run(["git", "diff", "--cached", "--quiet"])
        if diff.returncode == 0:
            return
        subprocess.run(["git", "commit", "-m", msg], check=True)
        subprocess.run(["git", "push", "origin", "main"], check=True)
        print(f"[+] Git committed and pushed: {msg}")
    except Exception as e:
        print(f"[!] Warning: Git commit/push failed: {e}")


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=29)
    parser.add_argument("--status", default="draft")
    args = parser.parse_args()

    articles = sorted([f for f in glob.glob(f"{NOV_DIR}/[0-9]*.md") if not f.endswith("-social.md")])
    pics = sorted(glob.glob(f"{NOV_DIR}/*_pic.jpg"))

    print(f"[*] Starting batch upload for November 2026: Articles {args.start:02d} to {args.end:02d} (status={args.status})")

    uploaded_count = 0
    skipped_count = 0
    failed = []

    for art in articles:
        num = int(os.path.basename(art).split("-")[0])
        if num < args.start or num > args.end:
            continue

        matched_pics = [p for p in pics if os.path.basename(p).startswith(f"{num:02d}-")]
        pic_path = matched_pics[0] if matched_pics else None

        print(f"\n==================================================")
        print(f"[*] Processing Article #{num:02d}: {os.path.basename(art)}")
        print(f"==================================================")

        with open(art, "r", encoding="utf-8") as f:
            md_text = f.read()
        meta, _ = parse_markdown_article(md_text)
        title = meta.get("Title") or meta.get("title") or ""
        slug = slugify_full_title(title)
        raw_kw = meta.get("Keywords") or meta.get("keywords") or ""
        focus_kw = raw_kw.split(",")[0].strip() if raw_kw else ""

        try:
            res = upload_post(
                article_path=art,
                image_path=pic_path,
                site="manifera",
                status=args.status,
            )
            post_id = res.get("id")
            media_id = res.get("featured_media", "")

            print(f"[+] Post successfully uploaded! ID: {post_id}, Media ID: {media_id}")

            update_inventory_stt(num)
            art_rel = os.path.relpath(art, os.getcwd()).replace("\\", "/")
            add_diary_entry(num, art_rel, title, slug, post_id, media_id, focus_kw)

            uploaded_count += 1

            if uploaded_count % 5 == 0:
                git_commit_push(f"docs(manifera): record upload progress up to article {num:02d} (November 2026)")

            time.sleep(4)

        except Exception as e:
            err_str = str(e).lower()
            if "already exists" in err_str or "aborting upload" in err_str:
                print(f"[*] Article #{num:02d} already exists on site. Marking inventory...")
                update_inventory_stt(num)
                skipped_count += 1
            else:
                print(f"[!] Error uploading article #{num:02d}: {e}")
                failed.append((num, str(e)))
                time.sleep(8)

    git_commit_push(f"docs(manifera): complete batch upload for November 2026 (articles {args.start:02d} to {args.end:02d})")
    print(f"\n[+] Batch upload finished! Newly uploaded: {uploaded_count}, Already existed: {skipped_count}, Failed: {len(failed)}")
    if failed:
        for num, err in failed:
            print(f"    [!] Failed #{num:02d}: {err}")


if __name__ == "__main__":
    main()
