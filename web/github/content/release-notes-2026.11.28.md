<p align="center">
  <img src="https://raw.githubusercontent.com/Choutes-Project/Choutes-Project/main/assets/banner.png" alt="Choutes Project" width="100%">
</p>

**Choutes Project 2026.11.28** puts the main applications on the installation image, sets up the Choutes Project kernel for your processor, brings every update from the own mirror repo.choutes.com, and comes with a redesigned Software and the official logo everywhere.

**[Download Choutes Project from choutes.com](https://choutes.com/download.html)** &nbsp;&middot;&nbsp; [How to install](https://help.choutes.com/installation.html) &nbsp;&middot;&nbsp; [System requirements](https://help.choutes.com/system-requirements.html) &nbsp;&middot;&nbsp; [News & Updates](https://blog.choutes.com)

| Image | Size | SHA-256 |
| --- | --- | --- |
| `choutes-project-2026.11.28-stable-x86_64.iso` | 4.8 GB | `b9541a4c698d68a2d4f10db4035c3152d77dcbc9a42f83eb468547bd8c680549` |

Download servers: [SourceForge](https://sourceforge.net/projects/choutes-project/files/2026.11.28/) &middot; [MediaFire](https://www.mediafire.com/folder/1qqgrrjvliosa/2026.11.28) &middot; [Google Drive](https://drive.google.com/drive/folders/1BNFvrvDOujTtSnHewXNxzLM-Vs-Wb8xk?usp=sharing) &middot; [Gofile](https://gofile.io/d/NGnK4SdR) &middot; [MEGA](https://mega.nz/folder/F7YyBRLC#5RSZS8GakhKJhAvc_2W2CA)

The checksum (`.sha256`) and the signature (`.sig`) of the image are attached below.

## What is new

### The installer
- **The main applications on the image:** ProtonPlus, Faugus Launcher, Flatseal, Haruna, Gwenview, Okular, KCalc, and Mission Center are never downloaded.
- **The other applications now or later:** during the installation, or after it, in the background at the first start with the internet.
- **A page for the kernel:** Modern on processors with x86-64-v3, LTS on every processor. The installer installs the Choutes Project kernel and removes the kernel of the installation image.
- **GRUB or systemd-boot:** GRUB is recommended; systemd-boot can be chosen on UEFI computers.
- **No server to choose:** every installation uses repo.choutes.com, with the Arch Linux Archive as the fallback.
- **Wi-Fi that connects:** USB Wi-Fi adapters and WPA2 and WPA3 networks; a Terminal button for network checks.
- **A clear picture on older AMD graphics** such as the Radeon R5 340X and the HD 7000 series.

### Starting the computer
- A new boot menu in the Choutes Project theme, with Restart, Shut Down, and the memory test.
- The Choutes Project kernel always starts first. With one kernel the menu stays hidden; with several kernels, or with another system such as Windows, it is shown for 5 seconds.
- The official logo in the boot splash and in the login splash.

### The mirror repo.choutes.com
- The signed Choutes Project packages and the Arch Linux packages of the tested date, from one place.
- GitHub and the Arch Linux Archive stay as the fallback, so an update always finds its files.
- [repo.choutes.com](https://repo.choutes.com) lists every package and every file, with search and download. packages.choutes.com now leads there.

### Software
- A new design: the places on the left (they can be hidden), the search in the middle, large pictures of the picks, and wide tiles with Get or Open.
- A large card for every application, with ratings and reviews of Flatpak applications.
- Categories that are never empty: the list of Flathub applications is downloaded by itself.
- A warning before an AUR package that is new, used by few people, or has no maintainer.

### Kernels, drivers, and tools
- **Kernel Manager:** add the kernels of Arch Linux (linux, linux-lts, linux-zen, and more) next to the Choutes Project kernel, or build one from the AUR.
- **Drivers:** an Updates filter and a clearer page.
- **Task Manager:** Mission Center, with Ctrl+Shift+Esc.
- **Reset System is no longer an application:** Restore Points takes the system back; for a fresh start, install again.

### The look
- The official Choutes Project logo everywhere, and the stick figure in a new style.
- The Choutes cursors, in a dark and a light version.
- The KDE window decoration Breeze in the Choutes Project colours, with round corners.
- Wallpapers that change by themselves, with the KDE wallpapers.

## Inside

| | |
| --- | --- |
| Desktop | KDE Plasma 6.8.2 |
| Kernels | `linux-choutesproject` 7.3.5 (x86-64-v3), `linux-choutesproject-lts` 6.18.64 (every processor) |
| Graphics | Mesa 26.2.7, for AMD and Intel graphics (NVIDIA graphics are not supported) |
| File system | Btrfs with snapshots before every system update |
| Arch Linux packages | From one tested date: 15 November 2026 |
| Packages | From [repo.choutes.com](https://repo.choutes.com) |

## Good to know

- The installation needs an internet connection.
- Turn off Secure Boot before you start from the USB drive.
- NVIDIA graphics are not supported.
- Online games with kernel anti-cheat may not run on Linux at all.

## Updating from an earlier version

Computers with Choutes Project 2026.11.21 receive this version in Software; there is no need to install again.

Computers with Choutes Project 2026.11.14 run this command once in a terminal, then update in Software:

```
sudo /usr/lib/choutes/system-update choutes choutes-release
```

## Help

Ask on the [Discord server](https://discord.gg/nYdsKv7Fra) (problems are solved fastest in #bug-reports), read the [Help Center](https://help.choutes.com), or [report a problem on GitHub](https://github.com/Choutes-Project/Choutes-Project/issues/new?template=bug_report.yml). Like Choutes Project? [Write a review on SourceForge](https://sourceforge.net/projects/choutes-project/reviews/).
