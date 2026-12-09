# Writing a post

From the `website` folder:

1. Create the page:

   ```
   python3 new-post.py "why this site looks like 1998"
   ```

   That makes `posts/why-this-site-looks-like-1998.html` with the title and
   today's date already filled in, and adds it to the top of `blog.html`.

2. Open the new file and write inside `<article>`. Every paragraph gets its
   own `<p>` tag. The template has a comment listing the other tags you need
   (headings, links, lists, code).

3. Open `blog.html` and replace `one line summary` with one real line about
   the post.

That's it. No build step, no framework.

## Doing it by hand

Copy `_template.html` to `posts/your-slug.html`, then replace `<!--TITLE-->`
and `<!--DATE-->` yourself and add the link to `blog.html` by copying an
existing entry.

## Notes

- `_template.html` is the layout. Editing it changes future posts only, not
  posts already created.
- The "recent posts" box in the sidebar of `index.html` is still hand-edited.
- All pages share `../style.css`, so changing a style once changes it
  everywhere.
