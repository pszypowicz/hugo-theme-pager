# Pager

A Hugo theme built around one performance rule. **The critical path of every page fits in the first TCP flight after the handshake (~14 KB Brotli-q11)**.

Pager is terminal-flavored, opinionated, and purpose-built for technical writing. The site title renders as a shell prompt, and the rest of the page stays quiet. Headings and body text use the system sans. Dates, metadata, tags, and code use the platform's monospace (`ui-monospace` / SF Mono / Cascadia Mono / Consolas). It ships:

- **No JavaScript on the production critical path.** On `main`, the only client-side JS is a one-line inline `onload` handler. It promotes the deferred stylesheet `<link>` from `preload` to `stylesheet`. A small debug overlay ships only on `hugo server` and on Cloudflare Pages preview branches other than `main` (see `layouts/_partials/debug.html`). Production builds emit zero overlay bytes.
- **Zero web fonts.** No `@font-face`, no `<link rel="preload" as="font">`, no `.woff2` shipped. The system stack renders immediately and stays. Nothing swaps in later, so there is no CLS race and no per-OS layout divergence.
- **Inlined critical CSS**, external deferred stylesheet with immutable cache.
- **Single left sidebar** carrying header, menu, and contextual widgets (categories / tags / TOC). Main column caps at 80ch.
- **ASCII-tree table of contents** instead of nested bullet lists.
- **Quiet footer** with a single line (`rss · source · top`, where `source` appears only when `params.repoURL` and a build commit SHA are set) and an optional theme credit.
- **WCAG AA contrast.** The color tokens meet 4.5:1 on the page and code backgrounds, and CI checks them. The syntax colors were checked to the same bar.
- **Print stylesheet** that turns posts into readable technical papers.

## Aesthetic

The page is neutral paper with one green accent (`#147844` on `#FBFBFA` in light mode, `#5FD08E` on `#0F1112` in dark mode), and `prefers-color-scheme` picks the mode. Green marks links, the current position (the active menu entry, the prompt `$`, and the cursor), and strings in code. The site title renders as a prompt, with a green `$` before the title and a static block cursor after it. Headings and post titles use the system sans, while dates, metadata, tags, and code use monospace. The theme adds no decorative glyphs, no shadows, and no rounded cards. Borders appear where the structure needs them, and negative space separates everything else.

| Light                           | Dark                                |
| ------------------------------- | ----------------------------------- |
| ![light](images/screenshot.png) | ![dark](images/screenshot-dark.png) |

## Requirements

- Hugo >= 0.172.0. The standard edition is enough, and no Sass is needed.

## Install

As a Hugo Module (recommended). From the root of your site:

```
hugo mod init github.com/you/your-site
```

Then in `hugo.toml`:

```toml
[module]
  [[module.imports]]
    path = "github.com/pszypowicz/hugo-theme-pager"
```

Followed by `hugo mod get -u`.

Or as a git submodule:

```
git submodule add https://github.com/pszypowicz/hugo-theme-pager.git themes/pager
```

Then in `hugo.toml`:

```toml
theme = "pager"
```

## Quick start

The fastest way to see Pager end-to-end is to copy the bundled example:

```
hugo new site my-blog
cd my-blog
git submodule add https://github.com/pszypowicz/hugo-theme-pager.git themes/pager
cp themes/pager/exampleSite/hugo.toml .
cp -R themes/pager/exampleSite/content/* content/
hugo server
```

`exampleSite/hugo.toml` is a full working config (widgets, menus, markup, permalinks). `exampleSite/content/` has three posts and an about page.

## Parameters

See `exampleSite/hugo.toml` for the full set. Widgets live under `[params.widgets]`:

```toml
[params]
  mainSections = ["post"]

  [params.sidebar]
    subtitle = "Hitchhiking through raw bits"

  [[params.widgets.homepage]]
    type = "about"

  [[params.widgets.homepage]]
    type = "categories"

  [[params.widgets.homepage]]
    type = "tags"

  [[params.widgets.page]]
    type = "about"

  [[params.widgets.page]]
    type = "toc"
```

Two optional params change the post header and the footer:

```toml
[params]
  # Tooltip on the "ai-assisted" marker of posts that set ai_assisted = true.
  # Without it, the marker has no tooltip.
  aiAssistedNote = "Drafted with AI, edited by the author before publishing"

  [params.footer]
    # Set to false to remove the "built with Hugo · theme pager" credit
    # from the footer. The default is true.
    credit = false
```

The footer shows a `source` link only when `params.repoURL` and a build commit SHA are both set. The theme reads the SHA from the `CF_PAGES_COMMIT_SHA` or `COMMIT_SHA` environment variable, and Hugo must be allowed to read it:

```toml
[params]
  repoURL = "https://github.com/you/your-site"

[security]
  [security.funcs]
    getenv = ['^HUGO_', '^CI$', '^CF_PAGES_', '^COMMIT_SHA$']
```

## Non-goals

Pager has no search, comments, galleries, analytics, theme switcher UI, multilingual switcher UI, mermaid diagrams, or smooth scrolling. The theme leaves these out on purpose. If you need them, add them yourself.

## Maintainer notes

Regenerate the gallery screenshots after any visible change:

```
npm install
npx playwright install chromium  # one-time, per machine
npm run screenshots
```

The script (`scripts/capture-screenshots.mjs`) builds `exampleSite/`
and serves it on a local ephemeral port. It drives headless Chromium
through three viewport and color-scheme combinations. It writes
`images/screenshot.png`, `images/screenshot-dark.png`, and
`images/tn.png`. Run it with `--help` for options.

## Credits

- Icon paths derived from [Tabler Icons](https://tabler.io/icons) - MIT.

## License

MIT. See [`LICENSE`](./LICENSE).
