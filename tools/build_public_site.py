"""Copy only approved public website files into dist/public."""

from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parent.parent
DESTINATION = ROOT / "dist" / "public"

PUBLIC_FILES = (
    "index.html",
    "about.html",
    "articles.html",
    "college-and-retirement-planning.html",
    "roth-conversion-ladders.html",
    "retirement-strategies.html",
    "checklists.html",
    "risk-questionnaire.html",
    "calculators.html",
    "contact.html",
    "client-portal.html",
    "disclosures.html",
    "terms-and-conditions.html",
    "privacy-policy.html",
    "sitemap.html",
    "styles.css",
    "script.js",
    "checklists.js",
    "risk-questionnaire.js",
    "calculators.js",
    "sitemap.xml",
    "robots.txt",
    "assets/andromeda-monogram.png",
    "assets/andrometa-orbital-1.webp",
    "assets/andrometa-orbital-2.webp",
    "assets/favicon-32.png",
    "assets/favicon.ico",
    "output/pdf/andromeda-retirement-readiness-checklist.pdf",
)


def main():
    missing = [name for name in PUBLIC_FILES if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("Missing public files: " + ", ".join(missing))

    if DESTINATION.exists():
        shutil.rmtree(DESTINATION)
    for name in PUBLIC_FILES:
        target = DESTINATION / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
    print(f"Built {len(PUBLIC_FILES)} public files in {DESTINATION}")


if __name__ == "__main__":
    main()
