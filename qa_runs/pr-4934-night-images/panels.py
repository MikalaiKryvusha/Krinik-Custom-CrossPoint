# Joins simulator shots into the labelled pictures for PR 11: python panels.py <runs> <out>
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
R, O = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); O.mkdir(exist_ok=True)
F = lambda n, s: ImageFont.truetype(f'C:/Windows/Fonts/{n}.ttf', s)
def panel(name, cols, gap=24, top=64, frame=3):
    ims = [(t, c, Image.open(R / f).convert('RGB')) for t, c, f in cols]; w, h = ims[0][2].size
    o = Image.new('RGB', (len(ims) * (w + 2 * frame) + (len(ims) + 1) * gap, h + 2 * frame + top + gap), '#f6f8fa'); d = ImageDraw.Draw(o)
    for k, (t, c, i) in enumerate(ims):
        x = gap + k * (w + 2 * frame + gap)
        d.text((x + w // 2 + frame, top // 2 + 2), t, font=F('segoeuib', 27), fill=c, anchor='mm')
        d.rectangle((x, top, x + w + 2 * frame - 1, top + h + 2 * frame - 1), fill=c); o.paste(i, (x + frame, top + frame))
    o.save(O / f'{name}.webp', quality=90, method=6); print(name, o.size, (O / f'{name}.webp').stat().st_size)
RED, GREEN, GRAY = '#b42318', '#177245', '#57606a'
panel('shakespeare-night', [('Night Mode, before', RED, 'before-night-portraits/shots/p2.webp'), ('Night Mode, after', GREEN, 'after-night-portraits/shots/p2.webp'), ('Day, unchanged', GRAY, 'after-day-portraits/shots/p2.webp')])
panel('schopenhauer-night', [('Night Mode, before', RED, 'before-night-portraits/shots/p1.webp'), ('Night Mode, after', GREEN, 'after-night-portraits/shots/p1.webp'), ('Day, unchanged', GRAY, 'after-day-portraits/shots/p1.webp')])
panel('test-pages-night', [('Grayscale, before', RED, 'before-night-test/shots/p3.webp'), ('Grayscale, after', GREEN, 'after-night-test/shots/p3.webp'), ('Gradient, before', RED, 'before-night-test/shots/p4.webp'), ('Gradient, after', GREEN, 'after-night-test/shots/p4.webp')])
