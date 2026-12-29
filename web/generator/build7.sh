#!/bin/bash
# Builds the three websites into ../site6, ../help6, ../pkgs6.
set -e
cd "$(dirname "$0")"
cp site7.css ../site6/assets/css/site.css
cp site7.js ../site6/assets/js/site.js
cp choutes-loader.js ../site6/assets/js/choutes-loader.js
python3 pages6.py ../site6
python3 help6.py ../help6
python3 pkgsite6.py ../pkgs6
