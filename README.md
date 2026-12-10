# Pager

A Hugo theme built around one performance rule. **The critical path of every page fits in the first TCP flight after the handshake (~14 KB Brotli-q11)**.

Pager is terminal-styled, opinionated, and purpose-built for technical writing. Chrome, headings, and code use the platform's monospace (`ui-monospace` / SF Mono / Cascadia Mono / Consolas). Body paragraphs stay in the system humanist sans for comfortable long-form reading. It ships:

- **No JavaScript on the production critical path.** On `main`, the only client-side JS is a one-line inline `onload` handler. It promotes the deferred stylesheet `<link>` from `preload` to `stylesheet`. A small debug overlay ships only on `hugo server` and on Cloudflare Pages preview branches other than `main` (see `layouts/_partials/debug.html`). Production builds emit zero overlay bytes.
- **Zero web fonts.** No `@font-face`, no `<link rel="preload" as="font">`, no `.woff2` shipped. The system stack renders immediately and stays. Nothing swaps in later, so there is no CLS race and no per-OS layout divergence.
- **Inlined critical CSS**, external deferred stylesheet with immutable cache.
- **Single left sidebar** carrying header, menu, and contextual widgets (categories / tags / TOC). Main column caps at 80ch.
- **ASCII-tree table of contents** instead of nested bullet lists.
- **Modeline footer** rendered like vim's status bar.
- **Print stylesheet** that turns posts into readable technical papers.

## Aesthetic

The accent is ember (terracotta), on warm off-white paper in light mode and on deep ink in dark mode. `prefers-color-scheme` picks the mode. The theme uses no purple, no shadows, and no rounded cards. Borders appear where the structure needs them, and negative space separates everything else. Monospace drives the chrome and the headings. Body copy flows in a humanist sans against the same grid.

| Light                           | Dark                                |
| ------------------------------- | ----------------------------------- |
| ![light](images/screenshot.png) | ![dark](images/screenshot-dark.png) |

## Requirements

- Hugo extended >= 0.160.0 (uses `.Fragments.Headings` and `resources.Fingerprint`).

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
    # from the modeline. The default is true.
    credit = false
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
