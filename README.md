# choutes-web

The ChoutesOS websites and everything around them that is not part of the system itself. This repository is
private. The system is in [choutes-pkgs](https://github.com/ChoutesOS/choutes-pkgs), [choutes-iso](https://github.com/ChoutesOS/choutes-iso),
and [choutes-calamares-config](https://github.com/ChoutesOS/choutes-calamares-config).

## Sites

| Site | Folder | Cloudflare Pages project |
| --- | --- | --- |
| [choutes.com](https://choutes.com) | `web/choutes.com/` | `choutes-web` |
| [help.choutes.com](https://help.choutes.com) | `web/help.choutes.com/` | `choutes-help` |
| [packages.choutes.com](https://packages.choutes.com) | `web/packages.choutes.com/` | `choutes-packages` |

Every push to `main` deploys all three sites. The folders are served as they are, with no build step, so build
the pages before you commit.

## Layout

| Path | Contents |
| --- | --- |
| `web/generator/` | The Python generators of the sites (English, Malay, and Chinese) |
| `web/packages.choutes.com/_worker.js` | Sends pacman to the `repo-x86_64` release of [packages](https://github.com/ChoutesOS/packages) and serves the package API |
| `web/blog/` | The blog Worker (`blog.choutes.com`) and its posts |
| `web/promo/` | The promotional videos: `landscape/` (16:9, home page) and `vertical/` (9:16, TikTok, Reels, Shorts) |
| `web/github/` | The content of the public GitHub repositories, the GitHub banner, and the release notes |
| `art/` | Artwork sources |
| `packgen/` | The release packs (`packNN.sh`) and the tools that made them, kept as a record |

## Building the pages

```sh
web/generator/build7.sh
```

`build7.sh` builds the three sites (Python 3) with `pages6.py`, `help6.py`, and `pkgsite6.py` into `web/site6`,
`web/help6`, and `web/pkgs6`; the served folders are the ones in the table above. The download
links of choutes.com are in `web/generator/release.json`. After a change to CSS, JavaScript, or pictures, raise
`ASSET_V` in `common6.py` so that browsers load the new files.

<sub>Developed by Choutes Project.</sub>
