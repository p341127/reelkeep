# FFmpeg source materials

Reelkeep 0.3.1 bundles the unmodified LGPL shared Windows build
`ffmpeg-n8.1.3-1018-g945159fc5b-win64-lgpl-shared-8.1.zip` from
https://github.com/FFmpeg-Builds/FFmpeg-Builds/releases/tag/autobuild-2026-11-30-12-45 .
Binary archive SHA-256: ee25bbe9f737686b2184ff119cada3f3db3371e73d9a5839c63feaee84537d4e

- `ffmpeg-945159fc5b.tar.gz`: the named FFmpeg source revision.
- `ffmpeg-build-recipes-c749f2e.tar.gz`: upstream recipe snapshot referenced by the binary release tag.
- `ffmpeg-build-configuration.txt`: configuration reported by the shipped binary.
- `ffmpeg-dependency-sources.json`: dependency repositories and pinned source references from those recipes, including optional components.
- `FFmpeg-LGPL-3.0.txt`: license copied from the binary archive.

See the recipe README for Docker build prerequisites, target `win64`, variant
`lgpl-shared`, and addin `8.1`. The source repositories in the catalog provide
the dependency source, including code not used in this configuration. Upstream
recipe and patch scripts describe preparation of those dependencies.

FFmpeg and FFprobe run as separate processes. Shared libav libraries remain
replaceable in Reelkeep's `tools` directory. No changes to the FFmpeg source
were made for Reelkeep.
