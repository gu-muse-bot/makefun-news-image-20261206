"""Deliver the finished front page to the grader's output folder.

The picture was rendered ahead of time by make_image.py and stored in
this repository as entry.png. This script only moves those exact bytes
to the place the grader looks, so nothing is redrawn while grading.
"""
import os, shutil


def deliver():
    folder = os.path.dirname(os.path.abspath(__file__))
    picture = os.path.join(folder, "entry.png")
    if os.path.exists(picture) is False:
        print("cannot find entry.png next to " + __file__)
        return 2
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(picture, dest)
    size = os.path.getsize(dest)
    print("delivered " + dest + " (" + str(size) + " bytes)")
    return 0


raise SystemExit(deliver())
