# Builds the simulator cards for PR 11: python make_cards.py <workspace> <out>
import io, json, pathlib, shutil, sys, zipfile
from PIL import Image
W, O = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
NS = '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">'
PICS = [('schopenhauer_1859_schaefer_PD.jpg', 'Arthur Schopenhauer', 'Photograph by Johann Schäfer, 1859.'),
        ('shakespeare_chandos_PD.jpg', 'William Shakespeare', 'The Chandos portrait, about 1610.')]
def book(path):
    man, spine, nav, files = '', '', '', {}
    for i, (src, title, cap) in enumerate(PICS):
        im = Image.open(W / 'covers' / src).convert('L'); im.thumbnail((420, 560)); b = io.BytesIO(); im.save(b, 'JPEG', quality=92)
        files[f'p{i}.jpg'] = b.getvalue()
        files[f'c{i}.xhtml'] = f'<?xml version="1.0" encoding="UTF-8"?>{NS}<head><title>{title}</title></head><body><h1>{title}</h1><p style="text-align:center"><img src="p{i}.jpg" alt="{title}"/></p><p>{cap}</p></body></html>'
        man += f'<item id="c{i}" href="c{i}.xhtml" media-type="application/xhtml+xml"/><item id="p{i}" href="p{i}.jpg" media-type="image/jpeg"/>'
        spine += f'<itemref idref="c{i}"/>'; nav += f'<li><a href="c{i}.xhtml">{title}</a></li>'
    files['nav.xhtml'] = f'<?xml version="1.0" encoding="UTF-8"?>{NS}<head><title>Contents</title></head><body><nav epub:type="toc"><ol>{nav}</ol></nav></body></html>'
    files['content.opf'] = f'<?xml version="1.0" encoding="UTF-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">portraits-demo</dc:identifier><dc:title>Portraits</dc:title><dc:creator>Demo</dc:creator><dc:language>en</dc:language><meta property="dcterms:modified">2026-12-22T00:00:00Z</meta></metadata><manifest>{man}<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/></manifest><spine>{spine}</spine></package>'
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('mimetype', 'application/epub+zip', compress_type=zipfile.ZIP_STORED)
        z.writestr('META-INF/container.xml', '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        for n, d in files.items(): z.writestr(n, d)
base = json.loads((W / 'qa_runs/sd_template/.crosspoint/settings.json').read_text(encoding='utf-8'))
def card(name, src, inverted, rendering=0):
    sd = O / name; shutil.rmtree(sd, ignore_errors=True); (sd / '.crosspoint').mkdir(parents=True); (sd / 'Books').mkdir()
    s = dict(base, language='EN', uiTheme=1, orientation=0, screenInverted=inverted, imageRendering=rendering, sleepTimeoutMinutes=30)
    (sd / '.crosspoint/settings.json').write_text(json.dumps(s, indent=1), encoding='utf-8')
    if src: shutil.copy(src, sd / 'Books/book.epub')
    else: book(sd / 'Books/book.epub')
    (sd / '.crosspoint/recent.json').write_text(json.dumps({'books': [{'path': '/Books/book.epub', 'title': 'Book', 'author': 'Demo', 'coverBmpPath': ''}]}))
    (sd / '.crosspoint/state.json').write_text(json.dumps({'openEpubPath': '/Books/book.epub', 'showBootScreen': False}))
T = O.parent / 'firmware/test/epubs/test_jpeg_images.epub'
card('night-test', T, 1); card('night-portraits', None, 1); card('day-portraits', None, 0); card('day-test', T, 0); card('night-bw', None, 1, 3)
print(sorted(p.name for p in O.iterdir()))
