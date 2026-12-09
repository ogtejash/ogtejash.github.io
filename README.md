# cloudside

Personal site of Tejash Raj.

Live at **https://ogtejash.github.io**

Plain HTML and CSS. No build step, no framework, no dependencies.

## Pages

| File | What it is |
|---|---|
| `index.html` | home |
| `blog.html` | list of posts |
| `projects.html` | projects |
| `now.html` | what I'm doing now |
| `socials.html` | links |
| `posts/` | one file per blog post |
| `style.css` | all styling, shared by every page |

## Preview locally

From this folder:

```
python3 -m http.server 8000
```

Then open http://localhost:8000

## Write a post

```
python3 new-post.py "post title"
```

That creates `posts/post-title.html` with the title and date filled in, and
adds it to the top of `blog.html`. Then:

1. Open the new file and write inside `<article>`.
2. Replace `one line summary` in `blog.html` with one real line.

See `posts/README.md` for details.

## Publish

```
git add -A
git commit -m "add post"
git push
```

GitHub Pages serves the `main` branch from the repo root and updates about a
minute after the push. `.nojekyll` turns off Jekyll so files are served as
written.
