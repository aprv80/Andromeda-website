"""Generate public image derivatives from originals. Requires Pillow."""

from pathlib import Path

from PIL import Image


ASSETS = Path(__file__).resolve().parent.parent / "assets"


def main():
    # Use the approved forest-green mark; retain its transparent background.
    with Image.open(ASSETS / "andromeda-monogram-green-source.png") as source:
        mark = source.convert("RGBA")
        mark = mark.crop(mark.getbbox())
        mark.thumbnail((305, 245), Image.Resampling.LANCZOS)
    mark.save(ASSETS / "andromeda-monogram.png", optimize=True)

    # Square tab icons contain the full mark with a small transparent margin.
    edge = max(mark.size) + 32
    icon = Image.new("RGBA", (edge, edge), (0, 0, 0, 0))
    icon.paste(mark, ((edge - mark.width) // 2, (edge - mark.height) // 2))
    icon.resize((32, 32), Image.Resampling.LANCZOS).save(
        ASSETS / "favicon-32.png", optimize=True
    )
    icon.save(ASSETS / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    # Keep original dimensions and alpha; only change the delivery encoding.
    for name in ("andrometa-orbital-1", "andrometa-orbital-2"):
        with Image.open(ASSETS / f"{name}-green.png") as artwork:
            artwork.save(
                ASSETS / f"{name}.webp", format="WEBP", quality=88, method=6
            )

    for name in (
        "andromeda-monogram.png", "favicon-32.png", "favicon.ico",
        "andrometa-orbital-1.webp", "andrometa-orbital-2.webp",
    ):
        print(f"{name}: {(ASSETS / name).stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
