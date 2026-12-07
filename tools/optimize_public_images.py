"""Generate public image derivatives from originals. Requires Pillow."""

from pathlib import Path

from PIL import Image


ASSETS = Path(__file__).resolve().parent.parent / "assets"


def main():
    # Match the original CSS crop at its native resolution; retain transparency.
    with Image.open(ASSETS / "andromeda-brand-board.png") as board:
        mark = board.convert("RGBA").crop((295, 40, 600, 285))
    mark.save(ASSETS / "andromeda-monogram.png", optimize=True)

    # Square tab icons contain the full mark with a small transparent margin.
    icon = Image.new("RGBA", (337, 337), (0, 0, 0, 0))
    icon.paste(mark, (16, 46))
    icon.resize((32, 32), Image.Resampling.LANCZOS).save(
        ASSETS / "favicon-32.png", optimize=True
    )
    icon.save(ASSETS / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    # Keep original dimensions and alpha; only change the delivery encoding.
    for name in ("andrometa-orbital-1", "andrometa-orbital-2"):
        with Image.open(ASSETS / f"{name}.png") as artwork:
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
