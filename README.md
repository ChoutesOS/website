<p align="center">
  <img src="https://raw.githubusercontent.com/ChoutesOS/.profile/main/assets/banner.png" alt="ChoutesOS" width="100%">
</p>

<p align="center">
  <a href="https://choutes.com">Website</a> &nbsp;&middot;&nbsp;
  <a href="https://choutes.com/download.html">Download</a> &nbsp;&middot;&nbsp;
  <a href="https://help.choutes.com">Help Center</a> &nbsp;&middot;&nbsp;
  <a href="https://blog.choutes.com">News</a> &nbsp;&middot;&nbsp;
  <a href="https://discord.gg/nYdsKv7Fra">Discord</a> &nbsp;&middot;&nbsp;
  <a href="https://www.youtube.com/@ChoutesOS">YouTube</a> &nbsp;&middot;&nbsp;
  <a href="https://www.facebook.com/ChoutesOS">Facebook</a> &nbsp;&middot;&nbsp;
  <a href="https://www.tiktok.com/@choutesproject">TikTok</a> &nbsp;&middot;&nbsp;
  <a href="https://choutes.com/donate.html">Donate</a>
</p>

# ChoutesOS websites

The ChoutesOS websites: [choutes.com](https://choutes.com), the [Help Center](https://help.choutes.com), [packages.choutes.com](https://packages.choutes.com) and the [blog](https://blog.choutes.com). The pages are made by Python generators in English, Malay and Chinese, and Cloudflare serves the built folders as they are, with no build step on its side, so build the pages before you commit.

## Sites

| Site | Folder | Served by |
| --- | --- | --- |
| [choutes.com](https://choutes.com) | `web/choutes.com/` | Cloudflare Pages `choutes-web` |
| [help.choutes.com](https://help.choutes.com) | `web/help.choutes.com/` | Cloudflare Pages `choutes-help` |
| [packages.choutes.com](https://packages.choutes.com) | `web/packages.choutes.com/` | Cloudflare Pages `choutes-packages` |
| [blog.choutes.com](https://blog.choutes.com) | `web/blog/` | Cloudflare Worker |

## Layout

| Path | Contents |
| --- | --- |
| `web/generator/` | The generators of the sites |
| `web/blog/` | The blog Worker and its posts |
| `web/promo/` | Promotional videos: `landscape/` (16:9, home page) and `vertical/` (9:16, short video sites) |
| `web/github/` | Text and banner used on the code repositories, and the release notes |
| `art/` | Artwork sources |
| `packgen/` | Earlier release packs and the tools that made them, kept as a record |

## Building the pages

```sh
web/generator/build7.sh
```

`build7.sh` builds the three sites with `pages6.py`, `help6.py` and `pkgsite6.py` into `web/site6`, `web/help6` and `web/pkgs6`; the served folders are the ones in the table above. The download links of choutes.com are in `web/generator/release.json`. After a change to CSS, JavaScript or pictures, raise `ASSET_V` in `common6.py` so that browsers load the new files.

## Help and bug reports

Ask on the [ChoutesOS Discord server](https://discord.gg/nYdsKv7Fra) or open an issue in this repository. To report a security problem, follow the [security policy](https://github.com/ChoutesOS/.profile/blob/main/SECURITY.md). You can also write to me at [admin@choutes.com](mailto:admin@choutes.com).

## License

This repository has no license file yet. The ChoutesOS name, logo, artwork, wallpapers and site text are not covered by any code license.

---

<sub>ChoutesOS is developed by Wafiq (Choutes Project) in Malaysia. The ChoutesOS name, logo and artwork are not covered by the license of this repository.</sub>
