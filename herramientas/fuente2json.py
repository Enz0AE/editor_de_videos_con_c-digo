"""Convierte una carpeta de fuentes (flyer.html o slide-XX.html + base.css + car.css + assets/) a un JSON importable por el editor."""
import re, sys, os, json, base64, mimetypes, glob, hashlib
folder, out, name, desc = sys.argv[1:5]
css = open(os.path.join(folder, 'base.css')).read() + '\n' + open(os.path.join(folder, 'car.css')).read()
css = re.sub(r'@font-face\{[^}]*\}\s*', '', css)
slides = sorted(glob.glob(os.path.join(folder, 'slide-*.html')))
flyer = os.path.join(folder, 'flyer.html')
files = slides or [flyer]
kind = 'carrusel' if slides else 'flyer'
assets, keymap = {}, {}

def asset(path):
    fp = os.path.join(folder, path)
    if fp not in keymap:
        k = 'a' + hashlib.md5(open(fp, 'rb').read()).hexdigest()[:8]
        m = mimetypes.guess_type(fp)[0]
        assets[k] = 'data:%s;base64,%s' % (m, base64.b64encode(open(fp, 'rb').read()).decode())
        keymap[fp] = k
    return 'user:' + keymap[fp]

def prefix(style, pre):
    if not pre: return style
    def fix(m):
        sels = ', '.join(pre + ' ' + s.strip() for s in m.group(1).split(','))
        return sels + '{'
    return re.sub(r'([^{}@]+)\{', fix, style)

parts = []
for i, f in enumerate(files, 1):
    h = open(f).read()
    st = '\n'.join(re.findall(r'<style>(.*?)</style>', h, re.S)).strip()
    body = re.search(r'<div class="page">(.*)</div>\s*</body>', h, re.S).group(1).strip()
    body = re.sub(r'src="(assets/[^"]+)"', lambda m: 'src="%s"' % asset(m.group(1)), body)
    if kind == 'carrusel':
        sid = 'd%d' % i
        if st: css += '\n/* diapositiva %d */\n' % i + prefix(st, '#' + sid)
        parts.append('<section class="slide" data-slide id="%s"><div class="page">\n%s\n</div></section>' % (sid, body))
    else:
        if st: css += '\n' + st
        parts.append('<div class="page">\n%s\n</div>' % body)
if kind == 'carrusel':
    css += '\n.slide{position:absolute;inset:0;overflow:hidden}'
t = dict(kind=kind, name=name, desc=desc, duration=0, width=1080, height=1350, html='\n'.join(parts), css=css, js='', assets=assets)
json.dump(t, open(out, 'w'), ensure_ascii=False)
print(out, kind, len(files), 'slides' if slides else '', len(assets), 'imgs', os.path.getsize(out) // 1024, 'KB')
