# Andromeda website

Public static website only, with one working copy and a separate Git repository. Edit HTML/CSS/JavaScript directly here; there is no draft folder. Existing approved website content and version labels were preserved.

Build with Python: `python3 tools/build_public_site.py`. The isolated output is `dist/public/`; the linked public readiness checklist is included. The app and its private data are absent.

## GitHub Pages

Work on the `development` branch and push changes there for review. When ready to publish, merge `development` into `main`. Only `main` can deploy; development pushes and manual workflow runs on development do not publish the website.

In the GitHub repository's Settings > Pages, choose **GitHub Actions** when ready to enable hosting. The prepared workflow builds the public allowlist and uploads only `dist/public/` on pushes to `main` or a manual workflow run on `main`. It does not deploy this repository's tools or documentation. Nothing has been published yet.

A GitHub-provided site URL can be used initially; configuring the existing custom domain/DNS is a separate step. No CNAME or DNS change was made. Standard site files use relative asset links, supporting repository Pages URLs.

The website includes phone/email contact options and an embedded Microsoft Forms contact form. Microsoft hosts and processes form responses; the site needs no custom backend. In the form owner's Microsoft Forms settings, enable **Get email notification of each response** to receive submission alerts. The public response form was checked without signing in; notification delivery must be verified by the owner in Microsoft Forms. Earlier Python backend work remains outside this repository and is not used by GitHub Pages.

Apple Command Line Tools are installed on this Mac for Git and Python. Commit and push website edits independently of the app.

## Website images and tab icons

Original PNG artwork remains in `assets/` for editing. The public allowlist deploys the small monogram PNG, WebP artwork, and favicon files instead of the full brand board and original decorative PNGs. Every page references the tab icons using relative URLs, compatible with both GitHub project hosting and the custom domain.

To regenerate the derivatives, run `python3 tools/optimize_public_images.py` in an environment with Pillow installed. The script crops the existing logo, preserves the decorative images' dimensions, and writes the optimized derivatives without modifying the originals. The normal public build uses these files directly and does not require Pillow.

## Adding articles

The [Articles page](./articles.html) is linked from every page footer. Until the first article is added, it displays a short empty-state message.

To publish an article, create its full HTML page using the site's shared header, footer, and styles. Copy the commented `article-entry` example in [articles.html](./articles.html) into the `article-list`, newest first. Set its title, brief summary, and both links to the full article; update the read-link's accessible label too. Titles and summaries display on one line, with ellipses for longer text on narrow screens. The empty message hides automatically when entries exist.

Add each local article HTML file and any new public assets explicitly to `PUBLIC_FILES` in [the build script](./tools/build_public_site.py), and add the article URL to [the XML sitemap](./sitemap.xml). Only allowlisted files are included in the public build. Run the build before pushing to `development` for review.
