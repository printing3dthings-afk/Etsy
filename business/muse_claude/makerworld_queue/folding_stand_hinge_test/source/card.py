from PIL import Image, ImageDraw, ImageFont
import glob
F = sorted(glob.glob('/usr/share/fonts/**/DejaVuSans.ttf', recursive=True))[0]
FB = sorted(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf', recursive=True))[0]
W, H = 1800, 1250
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
navy = (12, 35, 64); gray = (89, 101, 110)
d.rectangle([0, 0, W, 110], fill=navy)
d.text((40, 22), 'TEST CARD  ·  Folding stand hinge test', font=ImageFont.truetype(FB, 46), fill='white')
d.text((40, 76), 'Test piece only. Not the stand. Do not post.', font=ImageFont.truetype(F, 24), fill=(196, 206, 211))
for i, (f, lab) in enumerate([('out/R_folded.png', 'Folded (as it prints)'), ('out/R_open_face.png', 'Open: shelf out'), ('out/R_open_back.png', 'Open: kickstand clicked')]):
    t = Image.open(f).convert('RGB').resize((380, 380)); im.paste(t, (40 + i * 400, 135))
    d.text((40 + i * 400, 522), lab, font=ImageFont.truetype(FB, 22), fill=navy)
d.text((1250, 140), 'Print', font=ImageFont.truetype(FB, 30), fill=navy)
pr = ['PLA, 0.2 mm layers, supports OFF', 'Print flat exactly as the file sits', 'About 32 min and 16 g (our slice)', 'Let it cool before you move parts']
for j, s in enumerate(pr): d.text((1250, 185 + j * 38), '• ' + s, font=ImageFont.truetype(F, 22), fill='black')
d.text((1250, 360), 'First open', font=ImageFont.truetype(FB, 30), fill=navy)
fo = ['Push each leg end out of its catch', 'Swing until it stops and clicks', 'Flip the shelf up until it stops', 'A firm first push is normal']
for j, s in enumerate(fo): d.text((1250, 405 + j * 38), '• ' + s, font=ImageFont.truetype(F, 22), fill='black')
d.text((40, 575), 'Try these. Each one passes if:', font=ImageFont.truetype(FB, 32), fill=navy)
rows = [
 ('1  Moves by hand', 'Kickstand and shelf both swing with fingers only. Nothing stays stuck after the first push.'),
 ('2  Holds shut', 'Folded, turn it over and shake gently. Legs and shelf stay in.'),
 ('3  Clicks open', 'You feel a click at the end of the swing. Lift it by the frame: the legs stay open.'),
 ('4  Stop holds', 'Stand it on the legs and the bottom edge. Press hard on the top edge: legs do not spread or creak.'),
 ('5  Shelf holds', 'Press down hard on the shelf tip with a finger: it stays square to the face, no tilt.'),
 ('6  Plug fits', 'A USB-C cable plug drops through the gap between the shelf prongs.'),
 ('7  50 times', 'Open and close the kickstand 50 times and the shelf 50 times. Every click still clicks;'),
 ('', 'no white marks or cracks on the thin spring bars beside the legs and above the shelf.'),
]
y = 625
for a, b in rows:
    if a: d.text((40, y), a, font=ImageFont.truetype(FB, 26), fill='black')
    d.text((330, y + 2), b, font=ImageFont.truetype(F, 24), fill='black'); y += 50
d.rectangle([0, H - 120, W, H], fill=(236, 240, 243))
d.text((40, H - 105), 'Send back: a photo folded, a photo open from behind, and the number of any step that failed', font=ImageFont.truetype(FB, 26), fill=navy)
d.text((40, H - 60), '(and a close photo of the failed spot). Two failed test prints of the same fault stop this design.', font=ImageFont.truetype(F, 24), fill=gray)
im.save('out/TEST_CARD.png'); print('ok')
