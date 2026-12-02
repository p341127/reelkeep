# Reelkeep 0.3.1

The first public Windows preview of **Reelkeep by Touchpoint Labs** is available.

- Download the installer directly from the public Reelkeep repository without a GitHub account.
- Public installers now use the Reelkeep GitHub Releases feed for startup and manual update checks.
- Added bundled tool/runtime notices and public source references.
- Corrected the installer filename in the packaging manifest.
- Added installation help, privacy information, checksums, and public feedback forms.

## Install or update

Download **Reelkeep-win-Setup.exe**, close an older Reelkeep preview, and run the
installer. It includes .NET, yt-dlp, FFmpeg, FFprobe, and Deno. Existing history,
folders, and preferences use the same local app data directory.

If you installed a private preview through 0.3.0, install this public build once
to enable future update checks. Public builds offer **Settings → Check for
updates** and **Restart to update** when a newer package has been downloaded.

This is an unsigned Windows x64 preview. Windows may show an unknown publisher
or reputation warning. Respect your device's security policy. Other platforms
are not packaged yet.

Most people only need the installer. The `.nupkg` and feed files are for the
updater. **ThirdPartyNotices.zip** and **FFmpegSources.zip** provide component
materials. Compare the installer hash with **SHA256SUMS.txt** if verifying a download.
