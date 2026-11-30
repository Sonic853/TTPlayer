"""Combine this build's player and CodecAddIn ZIPs into ready-to-extract packages."""
import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path

from package_addin_bundles import parse_checksums, version_name, write_bundle


def read_payload(path):
    with zipfile.ZipFile(path) as archive:
        checksums = parse_checksums(archive.read('SHA256SUMS.txt').decode('utf-8-sig'))
        names = archive.namelist()
        if (len(names) != len({name.casefold() for name in names}) or
                set(names) != {*checksums, 'SHA256SUMS.txt'}):
            raise ValueError(f'{path.name}: duplicate entries or incomplete checksum manifest')
        files = {}
        for name, expected in checksums.items():
            data = archive.read(name)
            if hashlib.sha256(data).hexdigest() != expected:
                raise ValueError(f'{path.name}: SHA-256 mismatch for {name}')
            files[name] = data
        return files


def package_players_with_codec(output, version):
    version = version_name(version)
    codecs = read_payload(output / f'CodecAddIn-Rebuild-{version}.zip')
    if json.loads(codecs['addin-manifest.json'])['bundle'] != 'CodecAddIn-Rebuild':
        raise ValueError('Expected the CodecAddIn-Rebuild manifest')

    player_exes = {'TTPlayer.exe', 'TTPlayerRebuild.exe'}
    codec_paths = {name.casefold() for name in codecs}
    with tempfile.TemporaryDirectory(dir=output.parent) as temporary:
        stage = Path(temporary)
        for player in ('TTPlayer', 'TTPlayerRebuild'):
            source = output / f'{player}-{version}.zip'
            files = read_payload(source)
            if (files.keys() & player_exes) != {f'{player}.exe'}:
                raise ValueError(f'{source.name}: wrong player executable')
            if codec_paths.intersection(name.casefold() for name in files):
                raise ValueError(f'{source.name}: file collision with CodecAddIn-Rebuild')
            files.update(codecs)
            write_bundle(stage / f'{player}WithCodec-{version}.zip', files)

        # Keep previous output intact if either input package fails verification.
        for archive in stage.iterdir():
            archive.replace(output / archive.name)
            print(f'Packaged {archive.name}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--version', required=True, help='Final player release version')
    parser.add_argument('--output', type=Path, required=True, help='Directory containing the release ZIPs')
    args = parser.parse_args()
    package_players_with_codec(args.output, args.version)
