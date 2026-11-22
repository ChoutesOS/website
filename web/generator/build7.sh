#!/bin/bash
# Builds the three websites into ../site6, ../help6, ../pkgs6.
set -e
cd "$(dirname "$0")"
cp site7.css ../site6/assets/css/site.css
cp site7.js ../site6/assets/js/site.js
python3 pages6.py ../site6
# Pages that are written by hand (not made by pages6.py): copied in, so a rebuild keeps them.
cp static/*.html ../site6/
python3 help6.py ../help6
python3 pkgsite6.py ../pkgs6
