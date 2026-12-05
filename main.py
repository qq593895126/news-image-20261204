"""Entrypoint for the Dec 4 news-image entry.

Renders the 1024x1024 world-news summary image with render.py and writes
it to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when set), plus a
copy at assets/entry.png inside this repository. No network access; the
output is byte-identical on repeated runs.
"""

import os

import render

REPO_DIR = os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Where the graded image goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    image = render.render_image()
    dest = os.path.join(output_dir(), "entry.png")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    image.save(dest, format="PNG")

    # Keep a copy beside the code so the repo itself holds the image.
    local = os.path.join(REPO_DIR, "assets", "entry.png")
    os.makedirs(os.path.dirname(local), exist_ok=True)
    image.save(local, format="PNG")
    print(f"wrote {dest}")
    print(f"wrote {local}")


if __name__ == "__main__":
    main()
