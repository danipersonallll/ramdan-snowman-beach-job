#!/usr/bin/env python3
"""First shift at the beach: the snowman sells ice cream.

He is melting, the cone is melting, and he is pretending
neither is happening. Picture ships as picture.jpg, 1024x1024.
"""

import os
import shutil


def clock_in() -> None:
    """Place the bundled picture at entry.png for the judge."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    if os.path.getsize(source) > 1048576:
        raise ValueError("picture is over the 1 MiB gate")
    # Output folder from the harness when it names one.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    shutil.copyfile(source, os.path.join(folder, "entry.png"))


if __name__ == "__main__":
    clock_in()
