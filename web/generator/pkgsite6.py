#!/usr/bin/env python3
"""Builds packages.choutes.com. The pages come from reposite6.py, the same pages that the server
serves, so the two copies never differ. pkgsite6.py [OUT]"""
import pathlib
import runpy
import sys

HERE_DIR = pathlib.Path(__file__).resolve().parent
if len(sys.argv) < 2:
    sys.argv.append(str(HERE_DIR.parent / "packages.choutes.com"))
runpy.run_path(str(HERE_DIR / "reposite6.py"), run_name="__main__")
