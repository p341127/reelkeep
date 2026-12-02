# Maintainer release process

The application build is maintained separately. This repository hosts public
release files and documentation, and publishes approved builds with its own
repository-scoped GitHub Actions token.

## Approve a build

For each version, commit `release-config/VERSION/release.json` with the SHA-256
hashes of the installer and updater artifact ZIPs from the verified Windows
build. Add its release notes and exact FFmpeg source/build-recipe archive URLs
and checksums. Update source references and component notices when tool versions
change. The supplied artifacts must already be approved for public distribution.

## Publish

Run **Actions → Publish verified Windows release** with the version and two
short-lived HTTPS download URLs for those approved artifact ZIPs. URLs can be
signed download links from the build's artifact service. They must expose only
files intended for the public release, never application source or credentials.
Do not commit signed URLs into repository files. The workflow reads them from
the event payload and masks them in its command output.

The workflow verifies the artifact hashes before extracting a small allowlist
of filenames. It checks the updater's identity, version, package hash, and
installed feed address, gathers hash-pinned source materials, and creates
`SHA256SUMS.txt`. It stages assets on a draft release and publishes after all
uploads succeed. An already published version is never overwritten.

The following verification job downloads every published asset without an
access token and checks SHA-256 hashes and the update manifest. Existing draft
releases may be retried after a failed upload. Once published, corrections use
a new version. Keep the GitHub prerelease flag off for the stable update feed;
release notes still identify the application as a preview.

The permanent user links are the repository home, `/releases/latest`, and
`/releases/latest/download/Reelkeep-win-Setup.exe`.
