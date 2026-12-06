# rcubero.github.io

Source for <https://rcubero.github.io>: blog, projects and contact links.
Quarto builds the site, and GitHub Actions publishes it to GitHub Pages on every push to `main`.

## Layout

| Path | What it is |
|---|---|
| `_quarto.yml` | Site settings: title, `site-url`, navbar, theme |
| `index.qmd` | About page with contact links |
| `blog/index.qmd` | Blog listing; `feed: true` makes the RSS feed |
| `blog/posts/<date-slug>/index.qmd` | One folder per post |
| `projects/index.qmd` | Project grid, in the order listed there |
| `projects/*.qmd` | One page per project |
| `check_site.py` | Checks sources and the rendered feed; exit code 1 on failure |
| `.github/workflows/publish.yml` | Render, check, deploy |

## First-time setup

1. Install Quarto on the Mac: `brew install --cask quarto`.
2. Replace the three `TODO` placeholders in `index.qmd` (Bluesky, Instagram, email), or delete those link entries.
3. Preview locally: `quarto preview`. The site opens in the browser and reloads on save.
4. Render and check: `quarto render && python3 check_site.py`. It must print `OK`.
5. On GitHub, create a public repository named exactly `rcubero.github.io`. Push this folder to its `main` branch.
6. In the repository, open Settings → Pages and set Source to "GitHub Actions".
7. Open the Actions tab and wait for "Publish site" to finish. The site is then at <https://rcubero.github.io>.

The workflow runs `check_site.py` before deploying. If a placeholder is left or the feed is broken, the build fails and the old site stays up.

## RSS feed

The feed is at <https://rcubero.github.io/blog/index.xml>.
Quarto regenerates it on every render from the posts in `blog/posts/`.
Two settings make it work: `site-url` in `_quarto.yml` and `feed: true` in `blog/index.qmd`.
Without `site-url`, Quarto writes no feed.

Feed readers find it in three ways: the RSS icon in the navbar, the link in the footer, and a `<link rel="alternate">` tag that Quarto adds to the blog page.
To test it, paste `https://rcubero.github.io/blog/` into a feed reader such as NetNewsWire, or into <https://validator.w3.org/feed/>.

Each category also gets its own feed, for example `blog/index-meta.xml` for the `meta` category.
Draft posts (`draft: true`) stay out of the feed.

## Writing a post

1. Create `blog/posts/2027-01-15-short-slug/index.qmd`.
2. Start it with this front matter:

   ```yaml
   ---
   title: "Post title"
   description: "One sentence shown in the listing and the feed."
   date: 2027-01-15
   categories: [physics]
   ---
   ```

3. Write in Markdown. Math uses `$...$` and `$$...$$`. Put images in the same folder.
4. Run `quarto preview` to check, then commit and push.

A post can also be a Jupyter notebook (`index.ipynb`) or a `.qmd` with Python code cells.
Code runs only on your Mac. `freeze: auto` stores the results in `_freeze/`; commit that folder so the GitHub build can reuse them.

## Adding a project

Create `projects/<slug>.qmd` with `title`, `description` and `categories` in the front matter.
Use `categories: [Current, ...]` for present work and `[Past, ...]` for finished work.
Add an `image:` line for a thumbnail in the grid.
List the new file in `projects/index.qmd` at the position you want.

## Outside this repository

### about.me (about.me/rcubero)

Keep one button and nothing else:

- Headline: `Research scientist · Vienna, Austria`
- Bio: `Statistical physicist working in pharma. Blog, projects and contact: rcubero.github.io`
- Primary button: label `Blog & projects`, link `https://rcubero.github.io`
- Remove the old Notion "portfolio" link and the outdated QUANTRO and postdoc text.

### GitHub profile README (repository `rcubero/rcubero`)

Replace the Notion link with:

```markdown
Blog, projects and contact: [rcubero.github.io](https://rcubero.github.io)
```

Also update the profile itself (Settings → Public profile): website `https://rcubero.github.io`, and current affiliation and location.

### Old portfolio repository (`rcubero/rcubero_portfolio`)

Its GitHub Pages site is already offline (it returns 404), so no redirect is needed.
Archive the repository: Settings → General → Archive this repository.

### Notion

1. Export first, as an archive: open the page, ••• menu → Export → "Markdown & CSV", include subpages.
2. Then unpublish: Share → Publish → Unpublish.

Export before unpublishing. The 2023 copy used to build this site had only one-line summaries for four projects; the live Notion pages may hold more.
