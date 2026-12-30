"""Verify each scene's inline JavaScript offline. No 3D rendering or CDN needed."""
from html.parser import HTMLParser
from pathlib import Path
import json
import subprocess


class Scene(HTMLParser):
    def __init__(self):
        super().__init__()
        self.script_type = None
        self.modules = 0
        self.imports = {}

    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            self.script_type = dict(attrs).get('type', 'text/javascript')

    def handle_endtag(self, tag):
        if tag == 'script':
            self.script_type = None

    def handle_data(self, data):
        if self.script_type == 'importmap':
            self.imports = json.loads(data)['imports']
        elif self.script_type in ('text/javascript', 'module'):
            module = self.script_type == 'module'
            self.modules += int(module)
            mode = 'module' if module else 'commonjs'
            subprocess.run(['node', '--input-type=' + mode, '--check'],
                           input=data, text=True, check=True)


for filename in ['index.html']:
    scene = Scene()
    scene.feed((Path(__file__).resolve().parents[1] / filename).read_text(encoding='utf-8'))
    scene.close()
    assert scene.modules > 0, filename
    assert scene.imports['three'].startswith('https://cdn.jsdelivr.net/npm/three@'), filename
    base = scene.imports['three'].split('/build/')[0]
    assert any(url == base + '/examples/jsm/' for url in scene.imports.values()), filename
    print(filename, scene.modules, 'module(s) checked')
