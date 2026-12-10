# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `.github/scripts/check-contrast.py` runs in CI and fails the build if
  any text color token in `assets/css/_tokens.css` drops below WCAG AA
  (4.5:1) on the page or code background.

### Changed

- The palette is neutral paper with one green accent. Green marks
  links, the current position (the active menu entry, the prompt `$`,
  and the cursor), and strings in code. The text color tokens now meet
  WCAG AA. Previously the gray metadata text was 4.3:1 in light mode
  and 4.2:1 in dark mode.
- The site title renders as a shell prompt: a green `$`, the title,
  and a static green block cursor. It stays on one line and gets an
  ellipsis if it is too long.
- Headings and post titles use the system sans. Dates, metadata, tags,
  and code stay monospace.
- The menu, widget titles, headings, tags, inline code, list bullets,
  and related-post links lose their decorative glyphs (`./`, `❯`, `#`,
  `§`, brackets, backticks, dashes, and arrows).
- Post cards and the post page drop the uppercase category label above
  the title. The category now appears in the metadata line.
- Code blocks have no colored left bar. Syntax colors are mostly
  monochrome, with green strings and gray italic comments.
- The 404 page shows `cd: no such file or directory` and a link home.
  The favicon is the green block cursor.
- Menu entries and widget titles are no longer forced to lowercase.
  Configured names render as written.
- The category link in the post metadata points at the category's term
  page, so it follows multilingual and custom taxonomy URLs. It is
  omitted when the categories taxonomy is disabled.
- Sites that want the previous look can pin v0.3.x.

### Removed

- `assets/css/_modeline.css` is replaced by `assets/css/_footer.css`.
  The `.modeline*`, `.post-card__tag`, and `.post__category` classes
  are gone, so a site that overrides those files or classes must
  update them.
- The vim modeline footer is replaced by one quiet line,
  `rss · source · top`, where `source` appears only when
  `params.repoURL` and a build commit SHA are set.
  `params.footer.credit` still controls the
  optional theme credit.

## [0.3.0]

### Added

- `params.aiAssistedNote` sets the tooltip on the `ai-assisted` post
  marker.
- `params.footer.credit = false` removes the
  `built with Hugo · theme pager` credit from the modeline. The credit
  stays on by default.

### Changed

- The list header label above the title names the taxonomy on term
  pages (`Tag`, `Category`). Section and taxonomy pages drop the label,
  because their title already names the list. Previously the label
  showed Hugo's internal page kind (`Term`, `Taxonomy`, `Section`).
- The modeline mode on list pages names the list (`-- TAGS --`,
  `-- TAG --`, `-- POSTS --`). Previously it showed Hugo's page kind
  (`-- TAXONOMY --`, `-- TERM --`, `-- SECTION --`).
- The `ai-assisted` marker has no tooltip unless `aiAssistedNote` is
  set. Previously every site showed the same hardcoded first-person
  note, "Drafted with AI from my notes, edited before publishing". Set
  `aiAssistedNote` to keep that text.
- The stylesheets are plain CSS under `assets/css/`, bundled by Hugo's
  `css.Build`. The theme no longer needs Sass, so it builds on current
  Hugo releases, which no longer include LibSass. The output is pure
  ASCII, so `head/style.html` no longer strips a BOM. The deferred
  stylesheet moves from `/scss/rest.min.<hash>.css` to
  `/css/rest.<hash>.css`. (#19)
- The minimum Hugo version is 0.172.0, and the standard edition is
  enough. CI builds `exampleSite/` with that version.

### Fixed

- TOC link tooltips show typographic quotes as characters. On Hugo
  0.172, `plainify` output was escaped twice, so the heading
  `Don't panic` showed `Don&rsquo;t panic` in its tooltip.

## [0.2.5]

### Changed

- On narrow viewports, single views flow the main menu and the about
  widget below the article, menu first. Previously they stacked
  between the site header and the title. List views keep the sidebar
  order. `<body>` now carries a `kind-<kind>` class so CSS can scope
  by page kind.
- The TOC widget is now a native `<details>` disclosure, collapsed by
  default so a long contents tree no longer pushes the article title
  off the first mobile screen. Viewports of 768px and up force the
  closed element's content visible via `::details-content` and
  neutralize the toggle, so the desktop sidebar reads unchanged.
  Browsers without `::details-content` support degrade to a tappable
  collapsed disclosure at every width.
- Idle main-menu links render as lowercase `./name` paths with an
  accent-colored prefix. Previously an idle menu entry looked the same
  as the static subtitle text. Its only interactive cue was a hover
  color, which touch screens never show. The current-page
  entry keeps its `>` prompt marker.
- The `# ` prefix on widget titles is now generated by CSS
  (`.widget__title::before`) instead of being hardcoded per template.
  Previously only `toc` and `categories` carried it, and `tags` and
  config-supplied `about` titles did not. Now every widget title gets
  the same lockup.

## [0.2.4]

### Fixed

- Inline critical CSS no longer ships a leading UTF-8 BOM. If
  compressed output contains a non-ASCII code point, LibSass prepends
  a BOM, and the theme's glyph content strings contain such code
  points. Inside `<style>`, the BOM invalidates the first CSS rule,
  which is the `:root` custom-property block. So every `var()`-derived
  style died at first paint. When the deferred sheet declared the
  tokens again, the whole page reflowed. Current Chrome and
  Lighthouse charge that reflow as CLS 0.6-0.9 on every page, against
  a 0.01 budget. `head/style.html` now strips the BOM before inlining,
  and CI asserts that no BOM reaches rendered HTML. (#9)
- Code block geometry moved from the deferred stylesheet into the
  critical tier as `_code-layout.scss`. Geometry covers font metrics,
  padding, margins, border and scrollbar sizing, and overflow. The
  deferred swap can recolor code blocks but can never reflow them,
  whatever the arrival timing. The move costs ~80 B brotli on the
  consumer's worst-case critical path. (#9)

## [0.2.3]

### Added

- `scripts/capture-screenshots.mjs` plus `npm run screenshots`. The
  script builds `exampleSite/` and serves it on an ephemeral local
  port. It drives headless Chromium through three viewport and
  color-scheme combinations and writes the gallery PNGs to `images/`.
  It replaces the previous manual capture flow with a reproducible
  one. Playwright is declared under `optionalDependencies`, so CI's
  `npm ci --ignore-scripts` skips the browser-binary postinstall.
- README "Maintainer notes" section pointing at the script.

### Changed

- Refreshed `images/screenshot.png`, `images/screenshot-dark.png`,
  and `images/tn.png` against the current build. Picks up the
  system-monospace chrome and headings, the de-rounded `kbd`
  corners, and the current grid layout.

### Fixed

- `baseof.html` derives the `<html lang>` attribute from
  `.Site.Language.Locale`. Hugo 0.158 deprecated `.Site.LanguageCode`,
  which then warned on every consumer build. This raises the
  effective minimum Hugo version to 0.158. (#6)
- `exampleSite/hugo.toml` sets `locale` in place of the equally
  deprecated `languageCode` config key.

## [0.2.2]

### Added

- Self-hosted ESLint and `tsc --checkJs` for `assets/js/`. The theme
  ships `package.json` (eslint + typescript devDeps, `lint` /
  `typecheck` scripts) and `eslint.config.mjs`, and `ci.yml` gains a
  `lint` job. Consumers on Hugo Modules (where the theme's JS source
  is not in the consumer tree) no longer need to re-host this tooling.

## [0.2.1]

### Changed

- README and `theme.toml` describe the theme accurately: system
  monospace for chrome + headings + code, humanist sans for body.
  Drops the "monospace-first" framing that never matched the CSS.
- README install section adds Hugo Modules as the recommended path,
  and the "zero JavaScript" bullet reflects that the production build
  ships a one-line inline preload-swap handler.
- Dropped the no-op `"ss01" 1` font-feature-setting on headings. It
  selects a Cascadia stylistic set, and it did nothing after v0.2.0
  removed the font.

### Fixed

- `kbd` elements and the dev debug overlay pills use square corners,
  which follows the "no rounded cards" rule in the README.

### Removed

- Cascadia-Code credit in the README and a stale "Cascadia swaps in
  later" reference in `exampleSite/content/post/hello-world.md`, both
  left over after v0.2.0 dropped the font.

## [0.2.0]

### Changed

- `--mono-stack` falls through to `ui-monospace` / `SFMono-Regular`
  instead of pulling in Cascadia Code. The `font-display: optional`
  swap caused the iPad Safari layout shift. A fresh visit computed the
  layout against the fallback font, and a second visit computed it
  against the cached webfont. With no webfont, that swap is gone.
- Real grid fix for the "main column shifts right on long code lines
  or wide TOC titles" iPad bug:
  `grid-template-columns: var(--col-aside) minmax(0, 1fr)`,
  `.main { overflow-x: hidden }`, `pre`/`.highlight { min-width: 0 }`.
  Together these stop descendant min-content from inflating the main
  track.
- Inline `<code>` drops the bottom border (previously read as a link)
  and gains muted backtick pseudo-elements. Matches the terminal
  voice and mirrors the Markdown source.

### Added

- Dev-only debug overlay at `layouts/_partials/debug.html`. If
  `hugo.IsServer` is true or `CF_PAGES_BRANCH != "main"`, it renders
  two pills. The first is a readout of the viewport, page box, sidebar
  box, main box, and computed grid template, with tap-to-copy JSON.
  The second is an auto-reload toggle that polls the current URL
  every 5 s. If the modeline SHA changes, it reloads the page.
  Scripts live in `assets/js/overlay.js` and
  `assets/js/autoreload.js`, minified and fingerprinted via
  `js.Build`. Production on `main` ships zero bytes of this.
- `jsconfig.json` enables strict `checkJs` across `assets/js/**`.
- `.github/workflows/ci.yml` builds `exampleSite/` on every PR as a
  lightweight sanity gate. `actions/checkout` is pinned to v5.0.1 by
  SHA.
- `exampleSite/hugo.toml` allowlists `CF_PAGES_*` and `COMMIT_SHA` in
  `security.funcs.getenv` so the modeline footer's `os.Getenv` call
  clears Hugo's default policy on consumer sites.

### Removed

- `static/fonts/cascadia/*.woff2` (normal + italic variable faces),
  `assets/scss/_fonts.scss`, and the `@import "fonts"` in
  `rest.scss`. No more web fonts shipped.

## [0.1.9]

### Fixed

- iPad Safari sidebar-track inflation.
  `grid-template-columns: minmax(0, var(--col-aside)) 1fr` forces the
  minimum of the sidebar track to zero, so no descendant can widen it.
  `min-width: 0` on `.sidebar` / `.sidebar-bot` breaks the flex chain,
  so monospace min-content from TOC `<pre>` content cannot bubble up
  to the grid.

## [0.1.8]

### Changed

- Inline `<code>` loses the `border-bottom` that read as a link and
  gains `content` prefix / suffix in `--ink-3`.
- If `Site.Params.repoURL` is set, the modeline links the build SHA
  to a GitHub tree URL. Otherwise, it shows the SHA as a plain span.

### Fixed

- A TOC widget with non-wrapping content can report a larger
  min-content. `min-width: 0` on `.sidebar-col` stops WebKit from
  expanding the fixed grid track in that case.

## [0.1.7]

### Changed

- `--col-aside` widened from `20ch` to `22ch` so longer TOC titles
  stop truncating on tablet widths.

## [0.1.6]

### Changed

- Primary and secondary sidebars rejoin into a single sticky column.
  `baseof.html` wraps `sidebar.html` + `sidebar-bot.html` in
  `<div class="sidebar-col">`. `_layout.scss` switches to a
  two-column grid (`var(--col-aside) 1fr`) and lets the wrapper stay
  sticky on desktop.

## [0.1.5]

### Added

- If front matter sets `ai_assisted = true`, post meta renders an
  `ai-assisted` badge. It uses the ember accent, uppercase, and small
  caps tracking. A `title=` attribute explains the disclosure.

## [0.1.4]

### Changed

- Split sidebar into two partials so mobile readers see articles
  before taxonomy. Primary widgets (about, toc) render in
  `<aside class="sidebar">` above `<main>`. Secondary widgets render
  in `<aside class="sidebar-bot">` below it. On desktop, a
  `grid-template-areas` layout pins both asides to the left column,
  so the desktop view stays the same.
- Widgets opt into the secondary block with `position = "bot"` in
  site config. Anything without a `position` stays primary, so the
  change is source-compatible for existing sites.

### Added

- `layouts/_partials/sidebar-bot.html`. Only emits an `<aside>` when
  the current scope has at least one bot widget.

## [0.1.3]

### Changed

- Tighter TOC widget: line-height drops from 1.7 to 1.35 for a
  proper terminal feel.
- If a TOC entry is longer than the sidebar, it now truncates with an
  ellipsis. Previously it either clipped silently or wrapped and broke
  the tree alignment.
- TOC anchors carry a `title=` attribute so the full heading text
  surfaces on hover for truncated entries.

## [0.1.2]

### Added

- Default favicon: the ember `§` glyph on warm paper with a
  dark-mode swap via `prefers-color-scheme`. Lives in
  `static/favicon.svg` (~500 B) plus a 180 px PNG for iOS at
  `static/apple-touch-icon.png`.
- `<link rel="icon">` and `<link rel="apple-touch-icon">` in
  `head/meta.html`. Sites that drop their own `favicon.svg` /
  `apple-touch-icon.png` into their own `static/` automatically
  override the theme defaults via Hugo's static-file resolution.

## [0.1.1]

### Fixed

- Tag and category widgets now sort alphabetically. They ranged a Go
  map and so picked a new visit order on every build.
- About widget no longer renders an empty `<section>` when
  `[params.widgets.about].description` is unset.
- Print stylesheet suppresses the `§` prefix on H2/H3 headings. The
  glyph decorates the screen view and does not belong on paper.
- For an unknown icon name, the icon helper renders the name as
  visible text. A misconfigured social link then shows up and is easy
  to debug.

### Added

- `rel="prev"` / `rel="next"` on list pagination links for browsers,
  screen readers, and search engines.

## [0.1.0]

First public release.

### Added

- Layouts: `baseof`, `home`, `list`, `single`, `404`, partials for
  sidebar, footer (vim modeline), head meta/style, widget loader.
- Widgets: `about`, `categories`, `tags`, `toc` (ASCII-tree).
- Inline SVG icon sprite at `_partials/helper/icon.html` with
  `brand-github`, `brand-linkedin`, `rss`, `link` (Tabler-derived).
- SCSS split into inline critical (`critical.scss`: tokens, reset,
  typography, layout, widgets, article, modeline) and hashed deferred
  (`rest.scss`: code, chroma syntax, Cascadia @font-face, print).
- Cascadia Code variable WOFF2 (normal + italic) under
  `static/fonts/cascadia/`, loaded with `font-display: optional` and
  metric overrides for zero CLS.
- RSS feed auto-discovery via `<link rel="alternate">` in `head/meta`.
- On list pages, a post with no description falls back to `.Summary`.
- exampleSite: complete `hugo.toml`, three sample posts, About page.
- Screenshots for the themes.gohugo.io gallery (`images/screenshot.png`,
  `images/tn.png`).

### Performance

- Zero JavaScript on first paint.
- Zero web fonts on first paint. The system stack renders first, and
  Cascadia swaps in after it is cached.
- Inline critical CSS, external deferred stylesheet with immutable
  cache.
- Designed to fit under the 14 KB TCP initcwnd after Brotli-q11.
