# Help & FAQ

## Which file should I download?

Download **[Reelkeep-win-Setup.exe](https://github.com/p341127/reelkeep/releases/latest/download/Reelkeep-win-Setup.exe)**.
It contains the app and its required tools. You do not need the `.nupkg`, feed
JSON, or GitHub's “Source code” files to install Reelkeep.

## Windows blocked the installer

The current preview is unsigned, so Windows can show an unknown publisher or
reputation warning. Check that the file came from this repository's Releases
page, and verify its SHA-256 against that release's `SHA256SUMS.txt` if needed.
On a managed PC, contact your administrator. Some Windows security modes block
unsigned software entirely; respect those controls.

## Where are my downloads?

The **Download location** line on the main screen shows the folder for new
downloads. Select **Open download folder** to open it, or **Change…** to choose
another folder. A batch can use its own folder in the review window.

New installations start with a `Reelkeep` folder inside Downloads. Existing
preferences are preserved when upgrading. Playlist folders are created beneath
the selected location when that option is enabled.

## Why did a download fail?

Try **Best available video** or a different maximum quality. A site may not
provide compatible MP4 streams at the selected resolution. Also check free disk
space, access to your download folder, and whether the media is available in
your browser. Some links need sign-in or are unsupported.

Update Reelkeep and retry if the site recently changed. Updates include yt-dlp
and the other bundled tools. If it still fails, select **Copy error** on the
card and [report a problem](https://github.com/p341127/reelkeep/issues/new?template=bug_report.yml).
Remove private URLs, tokens, cookies, and other personal information before posting.

## Why does ETA change or disappear?

ETA describes the current stream, so it can change when yt-dlp switches from
video to audio. Merging and conversion show **Preparing file** with an
indeterminate indicator because a useful finish estimate may be unavailable.

## Can I change the theme or default quality?

Open **Settings** in the top navigation. Choose your appearance, folder, format,
maximum quality, subtitles, and simultaneous downloads. Select **Save settings**.
Each new review starts with those defaults, and you can override them for that batch.

## How do updates work?

Public builds check this repository's releases on startup and through
**Settings → Check for updates**. Once a new package is ready, finish or cancel
queued work and select **Restart to update**. Downloads and preferences are
stored outside the app installation.

Private previews through 0.3.0 did not include a feed. Close the app and run the
latest public installer once. That enables future update checks.

## What is stored on my computer?

Reelkeep stores its queue, history, settings, and cached thumbnails in the
`MediaDownloader` directory inside your Windows local application data folder
(`%LOCALAPPDATA%`). The historical folder name is intentional so upgrades can
reuse your library. Your media stays in your chosen download folders.

## Can I use it on macOS, Linux, or Android?

The public installer is currently for Windows x64. Packages for other platforms
are not available yet. Windows ARM running the x64 package has not been validated.

## Is there a daily download limit?

Reelkeep does not impose a daily video quota. Sites can impose their own limits,
and you should follow their rules and only download content you have permission to save.
