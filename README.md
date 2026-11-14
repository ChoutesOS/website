# choutes-web (private)

Everything of Choutes Project that is not in the source repositories of the system:
the three websites, the promotional videos, the content of the public GitHub repositories, and
the release packs. The system itself is in `choutes-pkgs`, `choutes-iso`, and
`choutes-calamares-config`.

## web/

| Folder | What it is |
| --- | --- |
| `generator/` | The Python generators of the three websites (English and Malay) |
| `choutes.com/` | choutes.com: the pages (made by `build5.py`) and all assets (fonts, CSS, JavaScript, pictures, video) |
| `help.choutes.com/` | help.choutes.com (made by `help5.py` from `help_pages_*.py`) |
| `packages.choutes.com/` | packages.choutes.com (made by `pkgsite.py`), with `_worker.js` that sends pacman to the GitHub release |
| `promo/landscape/` | The 16:9 video of the home page: `promo.html` drawn frame by frame by `render.js` (Playwright), with `music2.wav` |
| `promo/vertical/` | The 9:16 video for TikTok, Reels, and Shorts |
| `github/content/` | The content of the public repositories `Choutes-Project`, `.github`, and `packages`, and the notes of release 2026.11.14 |
| `github/banner.html`, `announce.html` | The GitHub banner and the announcement picture |

Build the websites (Python 3):

```sh
cd web/generator
python3 build5.py      # choutes.com (pages only; the assets are kept in choutes.com/assets)
python3 help5.py       # help.choutes.com
python3 pkgsite.py     # packages.choutes.com
```

The download links of choutes.com are in `generator/release.json` (`url` MediaFire,
`mirror` Google Drive, `mirror2` Gofile, `sha256`, `size`). After a change, raise `ASSET_V` in
`_head.py` (and `WIKI_V` in `help5.py`, `V` in `pkgsite.py`) so that browsers load the new files.

Publish: Cloudflare Pages, one project per site, Deployments, Create deployment, Production, and
upload a zip of the folder (its content at the top of the zip).

## packgen/

The release packs (`packNN.sh`) and the tools that made them. Each pack runs on the build computer
in `~/choutes-work`, is resumable, and was simulated before it was given out.
