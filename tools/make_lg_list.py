# Usage: python3 tools/make_lg_list.py path/to/LezoqIPTV-lg-webos.ipk 1.6.6
"""Writes docs/lg/apps.json (the list the LG Homebrew Channel reads) and com.lezoq.iptv.manifest.json
(upload that one to the same GitHub release as the .ipk). Run it again for every new LG version."""
import hashlib, json, os, sys

REPO = 'improsina-oss/Lezoq'
PAGES = 'https://improsina-oss.github.io/Lezoq'
ipk, version = sys.argv[1], sys.argv[2].lstrip('v')
name = 'LezoqIPTV-lg-webos.ipk'  # same name in every release
# Everything points at the release marked Latest, so no address holds a version. Upload the new .ipk and push
# the new list together: until both are done the size and hash don't match and LG TVs refuse the install.
if os.path.basename(ipk) != name:
    sys.exit(f'Name the file {name} (that is the name it must have in the release).')
data = open(ipk, 'rb').read()
rel = f'https://github.com/{REPO}/releases/latest/download'
manifest = {
    'id': 'com.lezoq.iptv', 'version': version, 'type': 'web', 'title': 'LEZOQ IPTV',
    'appDescription': 'IPTV player for your own Xtream Codes subscription',
    'iconUri': f'{PAGES}/lg/icon.png', 'sourceUrl': f'https://github.com/{REPO}', 'rootRequired': False,
    'ipkUrl': f'{rel}/{name}', 'ipkHash': {'sha256': hashlib.sha256(data).hexdigest()}, 'ipkSize': len(data),
}
apps = {
    'paging': {'page': 1, 'count': 1, 'maxPage': 1, 'itemsTotal': 1, 'prevUrl': None, 'nextUrl': None},
    'packages': [{
        'id': 'com.lezoq.iptv', 'title': 'LEZOQ IPTV', 'iconUri': f'{PAGES}/lg/icon.png',
        'manifestUrl': f'{rel}/com.lezoq.iptv.manifest.json', 'manifest': manifest, 'pool': 'non-free',
        'shortDescription': 'Netflix-style IPTV player for your own Xtream Codes subscription. Contains no channels. Personal use only.',
        'requirements': {'webosRelease': '>=6.0'},
    }],
}
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '..', 'docs', 'lg', 'apps.json')
json.dump(apps, open(out, 'w'), indent=2)
json.dump(manifest, open(os.path.join(os.path.dirname(os.path.abspath(ipk)), 'com.lezoq.iptv.manifest.json'), 'w'), indent=2)
print('wrote', os.path.normpath(out), 'and com.lezoq.iptv.manifest.json next to the .ipk')
