# Third-party components

Reelkeep is a Touchpoint Labs application built with open-source components.
Those components retain their own licenses and copyright notices. Reelkeep does
not modify the bundled yt-dlp, FFmpeg, FFprobe, or Deno executables.

| Component | Use | License and source |
| :--- | :--- | :--- |
| yt-dlp 2026.11.23 | Inspects and downloads media | [Release and source](https://github.com/yt-dlp/yt-dlp/releases/tag/2026.11.23). Its Windows bundle includes separately licensed dependencies; the complete upstream notices are included in the installer and notices archive. |
| FFmpeg / FFprobe n8.1.3-1018-g945159fc5b | Merging, conversion, and media inspection | LGPL v3 shared build. [FFmpeg source](https://github.com/FFmpeg/FFmpeg/tree/945159fc5b) · [Binary build](https://github.com/FFmpeg-Builds/FFmpeg-Builds/releases/tag/autobuild-2026-11-30-12-45). |
| Deno 2.9.8 | JavaScript support used by yt-dlp | [MIT and dependency notices](https://github.com/denoland/deno/tree/v2.9.8). The Deno and V8 license texts accompany the installer, with versioned source references. |
| .NET runtime 10.0.15 | Application runtime | [MIT and third-party notices](https://github.com/dotnet/runtime). Runtime notices are included. |
| Avalonia 12.2.1 | Desktop interface | [MIT](https://github.com/AvaloniaUI/Avalonia/tree/12.2.1). |
| Velopack 1.2.161 | Installation and updates | [MIT](https://github.com/velopack/velopack). |
| SkiaSharp 3.119.4 / HarfBuzzSharp 8.3.1.3 | Rendering and text shaping | [MIT and native dependency notices](https://github.com/mono/SkiaSharp). |
| Microsoft.Data.Sqlite 10.0.15 | Local settings and download history | [MIT](https://github.com/dotnet/efcore). |
| SQLite / SQLitePCLRaw 2.1.13 | Database engine and bindings | [SQLite public domain](https://sqlite.org/copyright.html) · [Apache-2.0 bindings](https://github.com/ericsink/SQLitePCL.raw). |
| Inter | Interface typography | [SIL Open Font License 1.1](https://github.com/rsms/inter). Copyright 2016 The Inter Project Authors. |
| Manrope | Headings and wordmark | [SIL Open Font License 1.1](https://github.com/google/fonts/tree/main/ofl/manrope). Copyright 2018 The Manrope Project Authors. Static 600/700 weight instances are used. |

The latest release contains **ThirdPartyNotices.zip**, **FFmpegSources.zip**, and
**SHA256SUMS.txt**. The source bundle includes FFmpeg's source snapshot, a build
recipe snapshot, the configuration reported by the bundled binary, and a
catalog of dependency source repositories and revisions. The build recipe
catalog includes optional components that are disabled in the LGPL build.

FFmpeg's shared libraries remain in the app's `tools` folder and are loaded by
the separate FFmpeg/FFprobe processes. The LGPL and GPL license texts accompany
the distribution. You may exercise the rights provided by the components'
licenses, including modifying or replacing those libraries as permitted by them.

The app's installation directory contains `licenses` and `tools/ffmpeg-notices`
with the notices for the shipped components. GitHub's automatic source ZIP for
this repository contains the public documentation; it is not the application
source or the FFmpeg source archive.

Reelkeep is not affiliated with or endorsed by YouTube, Google, Microsoft, or
the websites supported by yt-dlp. Names here identify the components and services.
