"""One Image: The Fridge at 3 A.M.

Writes the entry image to /output/entry.png. The artwork ships in this
repository as entry.png (1024x1024 PNG); this program only copies it,
using nothing beyond the Python standard library.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    destination = "/output/entry.png"
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")


if __name__ == "__main__":
    main()
