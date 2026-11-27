# luisnabais.github.io

Source for my personal website and blog, served at **[nabais.eu](https://nabais.eu)**.

The site is generated with [Pelican](https://getpelican.com/), a Python static site generator, and hosted on GitHub Pages.

## How this repository works

The repository has two branches with different purposes:

| Branch   | Contents                                    | Edit by hand? |
|----------|---------------------------------------------|---------------|
| `source` | Pelican config, theme and Markdown content  | **Yes**, all work happens here |
| `main`   | Generated static HTML served by GitHub Pages | **No**, overwritten on every deploy |

On every push to `source`, the GitHub Actions workflow ([.github/workflows/pelican.yml](.github/workflows/pelican.yml)):

1. Installs the Python dependencies from `requirements.txt`.
2. Builds the site with production settings (`pelican content -s publishconf.py`) into `output/`.
3. Publishes `output/` to the `main` branch (with the `nabais.eu` CNAME) using [`peaceiris/actions-gh-pages`](https://github.com/peaceiris/actions-gh-pages).

```
source branch ──push──▶ GitHub Actions ──pelican build──▶ main branch ──▶ nabais.eu
```

Any change committed directly to `main` will be lost on the next deploy.

## Repository layout

```
.
├── content/
│   ├── blog/          # Blog articles (Markdown) → /blog/<slug>.html
│   ├── pages/         # Static pages (Markdown) → /<slug>.html
│   └── images/        # Images copied as-is to the site
├── themes/
│   └── nabais/        # Site theme (Jinja2 templates + CSS)
├── pelicanconf.py     # Development settings (used by default)
├── publishconf.py     # Production settings (absolute URLs, feeds)
├── Makefile           # Shortcuts for common Pelican commands
└── requirements.txt   # Pinned Python dependencies
```

The theme in use is set by `THEME` in `pelicanconf.py`.

## Local development

### Requirements

- Python 3.10 or newer
- `make` (optional, for the shortcuts below)

### Setup

```bash
git clone https://github.com/luisnabais/luisnabais.github.io.git
cd luisnabais.github.io
git switch source

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

The `.venv/` and `output/` directories are git-ignored.

### Preview the site

```bash
source .venv/bin/activate
make devserver
```

Open <http://localhost:8000>. The site is rebuilt and the browser reloads automatically when files in `content/` or the theme change. Stop it with `Ctrl+C`.

Other useful targets (run `make help` for the full list):

| Command                | What it does                                       |
|------------------------|----------------------------------------------------|
| `make html`            | Build the site once into `output/`                 |
| `make devserver`       | Build, watch for changes and serve on port 8000    |
| `make devserver PORT=9000` | Same, on a different port                      |
| `make publish`         | Build with production settings (`publishconf.py`)  |
| `make clean`           | Delete `output/`                                   |

## Writing content

### New blog article

Create a Markdown file in `content/blog/`:

```markdown
Title: My New Article
Date: 2026-11-27 10:00
Category: DevOps
Slug: my-new-article
Authors: Luís Nabais
Summary: One-line summary shown in the blog index.

Article content in Markdown...
```

It will be published at `/blog/my-new-article.html`.

Add `Status: draft` to the header to keep an article out of the published site while you work on it.

### New page

Create a Markdown file in `content/pages/`, with a `Title` and a `Slug`. It will be published at `/<slug>.html`.

### Images

Put images in `content/images/` and reference them from Markdown with:

```markdown
![Description]({static}/images/my-image.png)
```

## Publishing

1. Preview locally with `make devserver`.
2. Commit your changes on the `source` branch.
3. Push:

   ```bash
   git push origin source
   ```

4. Follow the build in the repository's **Actions** tab (a deploy can also be triggered manually there, with **Run workflow**). When it finishes, the new version is live at [nabais.eu](https://nabais.eu) within a minute or two.

GitHub Pages must be configured (**Settings → Pages**) to serve from the `main` branch, root folder.

### Backup mirrors

The `origin` remote fetches from GitHub, but has extra push URLs (Codeberg, GitLab and a self-hosted Forgejo), so pushing `source` updates all of them at once. Mirrors are backups only: nothing is built or deployed from them.

CI pushes the generated `main` branch to GitHub only. Two Makefile targets, run from your machine with your own Git credentials, keep the mirrors complete:

| Command       | What it does |
|---------------|--------------|
| `make deploy` | Pushes `source` everywhere, waits for CI to update `main` on GitHub (up to 10 minutes, change with `DEPLOY_TIMEOUT=900`), then runs `make mirror` |
| `make mirror` | Copies `main` from GitHub to every mirror. Run it on its own if `make deploy` stopped halfway |

If a mirror is unreachable, Git reports the error for that URL and still pushes to the others.

## Updating dependencies

Dependencies are pinned in `requirements.txt`. To check for newer versions:

```bash
source .venv/bin/activate
pip list --outdated
```

Update the versions in `requirements.txt`, then reinstall and check that the site still builds:

```bash
pip install -r requirements.txt
make html
```
