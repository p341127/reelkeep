<p align="center">
  <img src="assets/banner.svg" alt="Reelkeep by Touchpoint Labs — Your media, ready offline." width="100%">
</p>

<p align="center">
  <strong>Videos. Playlists. Audio. Yours to keep.</strong><br>
  A desktop app for saving media with yt-dlp and FFmpeg.
</p>

<p align="center">
  <a href="https://github.com/p341127/reelkeep/releases/latest/download/Reelkeep-win-Setup.exe"><strong>↓ Download for Windows</strong></a>
  &nbsp;·&nbsp; <a href="https://github.com/p341127/reelkeep/releases/latest">Release notes</a>
  &nbsp;·&nbsp; <a href="#quick-start">Quick start</a>
  &nbsp;·&nbsp; <a href="docs/help.md">Help &amp; FAQ</a>
</p>

<p align="center"><sub>Free Windows x64 preview · By Touchpoint Labs · No account required</sub></p>

<img src="assets/downloads-dark.png" alt="Reelkeep showing compact media cards with thumbnails, progress, speed, ETA, and the download location" width="1100">

<p align="center"><sub>Screenshots use example media.</sub><br>
<a href="assets/downloads-light.png">Light theme</a> ·
<a href="assets/review.png">Download review</a> ·
<a href="assets/settings.png">Settings</a></p>

## Save it your way

| Feature | What you can do |
| :--- | :--- |
| **A video or a whole playlist** | Preview thumbnails, choose the items you want, and organise playlists into their own folders. |
| **The format you need** | Choose compatible MP4, best available video, original audio, MP3, or individual streams when the source exposes them. |
| **Quality under your control** | Set a maximum resolution for video downloads, then adjust it for each batch. |
| **Subtitles too** | Save separate caption files or embed them in video. Include automatic captions if available. |
| **Progress at a glance** | Follow ETA and transfer speed, search your history, retry interrupted jobs, and open saved files. |
| **Defaults that stay yours** | Save your theme, download folder, formats, subtitles, and simultaneous download limit. |

## Install

1. **[Download Reelkeep for Windows](https://github.com/p341127/reelkeep/releases/latest/download/Reelkeep-win-Setup.exe).**
2. Run `Reelkeep-win-Setup.exe` to install for your Windows user.
3. Open **Reelkeep** from the Start menu.

The installer includes .NET, yt-dlp, FFmpeg, FFprobe, and Deno. You do not need
Python, developer tools, or manual PATH configuration. No GitHub account is
needed to download the public installer.

**This is an unsigned preview.** Windows may show a publisher or reputation
warning. Only use downloads from this repository. If your device blocks the
installer, [see the installation help](docs/help.md#windows-blocked-the-installer)
and respect its security policy.

Windows 11 on Intel/AMD x64 is the recommended platform. Windows 10 22H2 x64 has
not been fully validated. Native Windows ARM, macOS, Linux, and Android packages
are not available yet.

## Quick start

1. Paste a link under **Add a video or playlist**. You can add several links on separate lines.
2. Select **Review download**. Check the media you want to keep.
3. Choose the format, quality, and subtitles. Use **Download location → Choose folder…** to pick a folder for this batch.
4. Select **Add to queue**.
5. When it finishes, use **Open file** or **Show in folder**.

Use **Change…** next to **Download location** to set where future downloads go.
Open **Settings** to choose light, dark, or system appearance and save your
preferred download defaults.

## A few examples

| I want to… | Choose… |
| :--- | :--- |
| Save a video for everyday playback | **MP4 · compatible video**, then a maximum quality. Use **Best available video** when compatible streams are unavailable. |
| Save music or a podcast | **Original audio** to keep the source codec, or **MP3 audio** for compatibility. |
| Keep a playlist | **Select all** and optionally **Create a folder for each playlist**. Clear any items you want to skip. |
| Choose a particular stream | **Custom · choose streams** for an individual link. Add audio when the selected video stream has none. |
| Include captions | **Separate files** or **Embed in video**, then language codes such as `en, es`. |

ETA estimates the current stream. Audio transfers and file processing may take
additional time. Missing thumbnails use a placeholder. A quality cap applies to
reported resolutions; sources without resolution metadata use an available stream.

## Updates

Installers from this public repository check its release feed when Reelkeep
starts. You can also select **Settings → Check for updates**. When an update is
ready, finish or cancel queued downloads, then select **Restart to update**.

If you used a private preview through version 0.3.0, install the newer public
installer once to enable the release feed. Your saved history, download folders,
and preferences use the same app data location. You can always update manually
by closing Reelkeep and running the latest installer.

## Downloads and verification

**[Latest release](https://github.com/p341127/reelkeep/releases/latest)** includes
the Windows installer, checksums, updater assets, and third-party materials.
Most people only need **`Reelkeep-win-Setup.exe`**. The `.nupkg` and feed files
are used by the updater. GitHub's automatic “Source code” ZIP contains this
downloads repository, not the application source or installer.

To check an installer's SHA-256 hash in PowerShell:

```powershell
Get-FileHash .\Reelkeep-win-Setup.exe -Algorithm SHA256
```

Compare it with `SHA256SUMS.txt` on the same release. This confirms file integrity;
it does not replace publisher signing.

## Help and feedback

[Help & FAQ](docs/help.md) ·
[Report a problem](https://github.com/p341127/reelkeep/issues/new?template=bug_report.yml) ·
[Suggest a feature](https://github.com/p341127/reelkeep/issues/new?template=feature_request.yml) ·
[Privacy](docs/privacy.md) · [Third-party components](THIRD-PARTY-NOTICES.md)

Website support depends on yt-dlp and can change. Private, DRM-protected, or
sign-in-only media may be unavailable. Save content you have permission to download.

Reelkeep is a Touchpoint Labs project. This repository is its public downloads,
release history, and feedback home. The application source is maintained separately.
