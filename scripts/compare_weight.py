"""Compare isolated theme payloads. This is not a network or rendering benchmark."""
import argparse
import gzip
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def assets(xml):
    result = {'XML': xml, 'CSS': re.search(rb'<b:skin><!\[CDATA\[(.*?)\]\]></b:skin>', xml, re.S)[1]}
    for match in re.finditer(rb"<script id='([^']+)'[^>]*>.*?</script>", xml, re.S):
        result[match[1].decode()] = match[0]
    return result


def weight(data):
    return f'{len(data):6} / {len(gzip.compress(data, mtime=0)) if data else 0:5}'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base', help='Local Git revision, for example 626ab4d')
    base = parser.parse_args().base
    before = assets(subprocess.check_output(['git', 'show', f'{base}:theme/balaio.xml'], cwd=ROOT))
    after = assets((ROOT / 'theme/balaio.xml').read_bytes())
    print('Component              base raw / gzip    current raw / gzip (bytes)')
    for name in sorted(before.keys() | after.keys()):
        print(f"{name:22} {weight(before.get(name, b''))}       {weight(after.get(name, b''))}")
