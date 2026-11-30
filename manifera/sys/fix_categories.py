#!/usr/bin/env python3
"""
fix_categories.py
-----------------
Scans all draft posts on Manifera that have category 1 (Uncategorized)
and updates them to their proper categories:
- Mobile-related: [7, 12] (Mobile Apps, Outsourcing)
- AI-related: [2400, 12] (AI, Outsourcing)
- General / Web / Architecture / Cloud: [12, 25] (Outsourcing, Web Apps)
"""

import os
import sys
import time

sys.path.append(os.path.join(os.path.dirname(__file__)))
from upload_to_wordpress import get_auth_token, call_mcp, SITE_ENDPOINTS

def get_target_categories(slug, title):
    text = f"{slug} {title}".lower()
    
    # Check AI
    if any(w in text for w in ["ai ", "ai-", "-ai", "artificial intelligence", "machine learning", "llm", "prompt", "copilot", "wrapper"]):
        return [2400, 12] # AI + Outsourcing
    
    # Check Mobile
    if any(w in text for w in ["mobile", "app-cost", "app cost", "ios", "android", "app-making", "app making", "app-building", "app building", "app-creation", "app creation"]):
        return [7, 12] # Mobile Apps + Outsourcing

    # Check eCommerce
    if any(w in text for w in ["ecommerce", "e-commerce", "shopify", "woocommerce", "magento"]):
        return [228, 12] # eCommerce + Outsourcing

    # Default: Outsourcing + Web Apps
    return [12, 25]

def main():
    token, ep = get_auth_token("manifera")
    print("[*] Fetching all posts with category 1 (Uncategorized)...")

    page = 1
    total_fixed = 0

    while True:
        res = call_mcp(ep, token, "wp_list_posts", {"categories": [1], "per_page": 50, "page": page, "status": "any"}, site_key="manifera")
        if not isinstance(res, dict):
            print(f"[!] Error fetching posts: {res}")
            break

        posts = res.get("posts", [])
        if not posts:
            print("[+] No more posts with category 1 found.")
            break

        print(f"[*] Page {page}: Found {len(posts)} posts to categorize.")

        for p in posts:
            post_id = p.get("id")
            slug = p.get("slug", "")
            title_rendered = p.get("title", {}).get("rendered", "") if isinstance(p.get("title"), dict) else str(p.get("title", ""))

            target_cats = get_target_categories(slug, title_rendered)
            print(f"[*] Updating post {post_id} ('{slug[:40]}...') -> Categories: {target_cats}")

            try:
                call_mcp(ep, token, "wp_update_post", {"post_id": post_id, "categories": target_cats}, site_key="manifera")
                total_fixed += 1
                time.sleep(2.5)
            except Exception as e:
                print(f"[!] Error updating post {post_id}: {e}")
                time.sleep(5)

        # Since we update them, they won't appear on category 1 anymore, so we stay on page 1
        # Let's verify if there are still posts with category 1
        check_res = call_mcp(ep, token, "wp_list_posts", {"categories": [1], "per_page": 1, "status": "any"}, site_key="manifera")
        if isinstance(check_res, dict) and len(check_res.get("posts", [])) == 0:
            print("[+] All posts have been removed from Uncategorized!")
            break

    print(f"\n[+] Successfully updated categories for {total_fixed} posts!")

if __name__ == "__main__":
    main()
