"""Publish hash-pinned build artifacts using this public repo's Actions token.

Artifact URLs only grant short-lived access to binaries approved for public release.
Read URLs from the event file rather than interpolating them into shell commands.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import urllib.parse
import urllib.request
import zipfile

root = Path(__file__).resolve().parents[1]
event = json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())
inputs = event['inputs']
version = inputs['version']
if not re.fullmatch(r'\d+\.\d+\.\d+', version):
    raise SystemExit('Invalid release version.')
config_dir = root / 'release-config' / version
config = json.loads((config_dir / 'release.json').read_text())
if config['version'] != version:
    raise SystemExit('Version does not match the approved release configuration.')
repository = os.environ['GITHUB_REPOSITORY']
if repository != 'p341127/reelkeep':
    raise SystemExit('This publication configuration is for p341127/reelkeep.')
tag = 'v' + version
stage = Path(os.environ['RUNNER_TEMP']) / 'reelkeep-release'
work = Path(os.environ['RUNNER_TEMP']) / 'reelkeep-downloads'
stage.mkdir()
work.mkdir()

def sha(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()

def download(url, destination, expected):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != 'https' or not parsed.hostname or parsed.username or parsed.password:
        raise SystemExit('Artifact downloads require an HTTPS URL without userinfo.')
    print('::add-mask::' + url, flush=True)
    request = urllib.request.Request(url, headers={'User-Agent': 'Reelkeep-release'})
    with urllib.request.urlopen(request, timeout=180) as response, destination.open('wb') as file:
        total = 0
        while chunk := response.read(1024 * 1024):
            total += len(chunk)
            if total > 600 * 1024 * 1024:
                raise SystemExit('Artifact exceeds the expected size limit.')
            file.write(chunk)
    if sha(destination) != expected:
        raise SystemExit('Downloaded artifact differs from the approved build hash.')
    print('Verified build archive:', destination.name, flush=True)

package_name = f'MediaDownloader.Desktop-{version}-full.nupkg'
required = {'Reelkeep-win-Setup.exe', package_name, 'assets.win.json', 'releases.win.json', 'RELEASES', 'ThirdPartyNotices.zip'}
seen = set()
for name in ['installer', 'updater']:
    archive = work / (name + '.zip')
    download(inputs[name + '_artifact_url'], archive, config[name + '_artifact_sha256'])
    with zipfile.ZipFile(archive) as zipped:
        if sum(info.file_size for info in zipped.infolist()) > 700 * 1024 * 1024:
            raise SystemExit('Unexpected artifact contents size.')
        for info in zipped.infolist():
            if info.filename not in required or info.filename in seen:
                raise SystemExit('Unexpected or duplicate artifact filename.')
            seen.add(info.filename)
            zipped.extract(info, stage)
if seen != required:
    raise SystemExit('Required release files are missing.')
feed = json.loads((stage / 'releases.win.json').read_text(encoding='utf-8-sig'))
full = [a for a in feed['Assets'] if a['Type'] == 'Full']
if len(full) != 1:
    raise SystemExit('Expected exactly one full update package.')
asset = full[0]
package = stage / package_name
if asset['PackageId'] != 'MediaDownloader.Desktop' or asset['Version'] != version or asset['FileName'] != package_name:
    raise SystemExit('Unexpected updater identity or version.')
if asset['Size'] != package.stat().st_size or asset['SHA256'].lower() != sha(package):
    raise SystemExit('Update feed size or hash is invalid.')
manifest = json.loads((stage / 'assets.win.json').read_text(encoding='utf-8-sig'))
if any(a['RelativeFileName'] not in required for a in manifest):
    raise SystemExit('Packaging manifest refers to an absent file.')
with zipfile.ZipFile(package) as zipped:
    address = zipped.read('lib/app/update-repository.txt').decode('utf-8-sig').strip()
    if address != 'https://github.com/p341127/reelkeep':
        raise SystemExit('Installed update feed address is incorrect.')

# Source materials use fixed upstream revisions and checked source archive hashes.
with zipfile.ZipFile(stage / 'FFmpegSources.zip', 'w', zipfile.ZIP_STORED) as zipped:
    for source in config['source_archives']:
        if Path(source['name']).name != source['name']:
            raise SystemExit('Source archive filename must be a basename.')
        target = work / source['name']
        download(source['url'], target, source['sha256'])
        zipped.write(target, source['name'])
    for filename in ['FFmpeg-README.md', 'FFmpeg-LGPL-3.0.txt', 'ffmpeg-build-configuration.txt']:
        zipped.write(config_dir / filename, filename)
    zipped.write(root / 'docs/ffmpeg-dependency-sources.json', 'ffmpeg-dependency-sources.json')
checksums = ''.join(sha(file) + '  ' + file.name + '\n' for file in sorted(stage.iterdir()))
(stage / 'SHA256SUMS.txt').write_text(checksums)

def gh(*arguments, capture=False):
    return subprocess.run(['gh', *arguments], check=True, text=True,
                          stdout=subprocess.PIPE if capture else None).stdout

releases = json.loads(gh('release', 'list', '--repo', repository, '--limit', '100', '--json', 'tagName,isDraft', capture=True))
existing = next((r for r in releases if r['tagName'] == tag), None)
if existing and not existing['isDraft']:
    raise SystemExit('Refusing to replace a published version. Use a new version.')
notes = root / 'release-config' / version / 'release-notes.md'
if not existing:
    gh('release', 'create', tag, '--repo', repository, '--target', os.environ['GITHUB_SHA'],
       '--title', f'Reelkeep {version} — Windows preview', '--notes-file', str(notes), '--draft')
gh('release', 'upload', tag, '--repo', repository, '--clobber', *(str(p) for p in sorted(stage.iterdir())))
gh('release', 'edit', tag, '--repo', repository, '--title', f'Reelkeep {version} — Windows preview',
   '--notes-file', str(notes), '--draft=false', '--latest')
with Path(os.environ['GITHUB_OUTPUT']).open('a') as output:
    output.write('tag=' + tag + '\n')
print('Published:', f'https://github.com/{repository}/releases/tag/{tag}')
