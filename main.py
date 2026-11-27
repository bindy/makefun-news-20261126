"""make.fun bounty: Sum up 26 November's world news in one image.

The entry program. It does not use the network and it does not use
randomness: it copies the image bundled with this repository (entry.png,
1024x1024) to /output/entry.png. Two runs write the same bytes.
"""
import os
import shutil


def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    origin = os.path.join(folder, "entry.png")
    os.makedirs("/output", exist_ok=True)
    destination = os.path.join("/output", "entry.png")
    shutil.copy(origin, destination)
    size = os.path.getsize(destination)
    print("Wrote {} ({} bytes)".format(destination, size))


if __name__ == "__main__":
    main()
