import json, copy, shutil, os
wx = json.load(open('wx/manifest.json'))
ic = json.load(open('icon/manifest.json'))
print('icon appearances', ic.get('appearances'))
for r in ic['renditions']:
    print('icon rendition', r['name'], r['key'], r['content']['type'])
# find dark renditions from actool output
dark = [r for r in ic['renditions'] if r['key'].get('appearance') == ic['appearances'].get('UIAppearanceDark')]
print('dark found', len(dark))
# remove any existing dark in wx, then transplant for idiom 1 and 2
wx['renditions'] = [r for r in wx['renditions'] if r['key'].get('appearance') != 1]
tmpl = [r for r in wx['renditions'] if r['name'] == 'AppIcon_1024_tinted.png'][0]
for idiom in (1, 2):
    src = dark[0]
    d = copy.deepcopy(tmpl)
    d['key'] = dict(tmpl['key']); d['key']['appearance'] = 1; d['key']['idiom'] = idiom
    d['name'] = 'AppIcon_1024_dark.png'
    d['pixel_format'] = src.get('pixel_format', 'ARGB')
    d['color_space_id'] = src.get('color_space_id', 1)
    d['width'] = src['width']; d['height'] = src['height']
    content = copy.deepcopy(src['content'])
    # copy referenced file into wx tree
    for field in ('file', 'preview', 'original'):
        if content.get(field):
            rel = content[field]
            dst = os.path.join('wx', rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy(os.path.join('icon', rel), dst)
    d['content'] = content
    wx['renditions'].append(d)
    # multisize stub with dark appearance
    stub = [r for r in wx['renditions'] if r['name'] == 'AppIcon' and r['content']['type'] == 'multisize' and r['key'].get('idiom') == idiom and 'appearance' not in r['key']][0]
    s = copy.deepcopy(stub); s['key']['appearance'] = 1
    wx['renditions'].append(s)
json.dump(wx, open('wx/manifest.json', 'w'))
print('transplanted')
