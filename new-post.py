#!/usr/bin/env python3
"""
Create a new blog post page and list it on blog.html.

Usage:
    python3 new-post.py "why this site looks like 1998"

It copies posts/_template.html to posts/<slug>.html with the title and
today's date filled in, then adds a link to it at the top of blog.html.
After that you only edit posts/<slug>.html and write inside <article>.
"""

import datetime
import html
import pathlib
import re
import sys

SITE = pathlib.Path(__file__).parent
POSTS = SITE / "posts"
BLOG = SITE / "blog.html"


def main():
    if len(sys.argv) < 2:
        print('usage: python3 new-post.py "post title"')
        sys.exit(1)

    title = " ".join(sys.argv[1:]).strip()
    if not title:
        print('usage: python3 new-post.py "post title"')
        sys.exit(1)

    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    post_file = POSTS / f"{slug}.html"
    if post_file.exists():
        print(f"already exists: {post_file}")
        sys.exit(1)

    # "9 dec 2026"
    date = datetime.date.today().strftime("%-d %b %Y").lower()

    # 1. the post page itself, from the template
    template = (POSTS / "_template.html").read_text()
    page = template.replace("<!--TITLE-->", html.escape(title)).replace("<!--DATE-->", date)
    post_file.write_text(page)

    # 2. add it to the top of the list on blog.html
    blog = BLOG.read_text()
    entry = (
        "\n"
        "          <div class=\"post\">\n"
        "            <div class=\"post-head\">\n"
        f"              <a href=\"posts/{slug}.html\">{html.escape(title)}</a>\n"
        f"              <span class=\"post-date\">{date}</span>\n"
        "            </div>\n"
        "            <p>one line summary</p>\n"
        "          </div>\n"
    )
    blog = blog.replace("<!-- POSTS -->", "<!-- POSTS -->" + entry, 1)

    # the "nothing published yet" note is no longer true
    blog = re.sub(r'\n\s*<p class="muted empty-state">.*?</p>\n', "\n", blog, flags=re.S)

    BLOG.write_text(blog)

    print(f"created {post_file.relative_to(SITE)}")
    print()
    print("next:")
    print(f"  1. open {post_file.relative_to(SITE)} and write inside <article>")
    print("  2. open blog.html and replace 'one line summary' with one real line")


if __name__ == "__main__":
    main()
