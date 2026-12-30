#!/bin/bash
# Builds the three websites into ../choutes.com, ../help.choutes.com, ../packages.choutes.com.
set -e
cd "$(dirname "$0")"
cat site7.css site8.css > ../choutes.com/assets/css/site.css
cp site7.js ../choutes.com/assets/js/site.js
rm -f ../choutes.com/assets/js/choutes-loader.js ../help.choutes.com/assets/js/choutes-loader.js ../packages.choutes.com/assets/js/choutes-loader.js
python3 pages6.py ../choutes.com
python3 help6.py ../help.choutes.com
python3 pkgsite6.py ../packages.choutes.com
