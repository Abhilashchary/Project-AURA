from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from pathlib import Path
import math
P=Path(__file__).resolve().parent; W,H=842,595
c=canvas.Canvas(str(P/'R2_blueprint.pdf'),pagesize=(W,H)); c.setTitle('AURA R2 | Mechanical integration drawings')
ink=HexColor('#17334a'); muted=HexColor('#526b7c'); blue=HexColor('#247d9b'); line=HexColor('#b3c7d1'); pale=HexColor('#eaf2f5')
def text(x,y,s,size=10,col=ink,bold=False):
 c.setFillColor(col); c.setFont('Helvetica-Bold' if bold else 'Helvetica',size); c.drawString(x,y,s)
def header(n,title,sub):
 c.setFillColor(ink); c.rect(0,H-82,W,82,fill=1,stroke=0); text(28,H-32,'AURA / R2',18,white,True); text(28,H-56,title,16,white,True); text(390,H-32,sub,10,white); text(390,H-55,'MECHANICAL ALPHA  |  BENCH FIT-CHECK ONLY',10,white,True)
 c.setStrokeColor(line); c.line(28,48,W-28,48); text(28,28,'REV 0.3  |  07 DEC 2026  |  mm unless stated  |  NOT FOR FLIGHT',9,muted); text(W-95,28,f'SHEET {n} / 2',9,ink,True)
def dim(x1,y1,x2,y2,label):
 c.setStrokeColor(blue); c.setLineWidth(.7); c.line(x1,y1,x2,y2)
 a=math.atan2(y2-y1,x2-x1)
 for x,y,b in [(x1,y1,a),(x2,y2,a+math.pi)]:
  for t in [-.45,.45]: c.line(x,y,x+6*math.cos(b+t),y+6*math.sin(b+t))
 text((x1+x2)/2+3,(y1+y2)/2+5,label,9,blue,True)
def box(x,y,w,h,label):
 c.setFillColor(pale); c.setStrokeColor(line); c.roundRect(x,y,w,h,6,fill=1,stroke=1); text(x+12,y+h-21,label,11,ink,True)
header(1,'General arrangement and stack','Scale: schematic layout; numeric dimensions govern')
text(30,492,'A   TOP VIEW / ROTOR & SHELL KEEP-OUT',11,ink,True)
s=.93; cx,cy=221,280; p=300/math.sqrt(8)
for x in [-p,p]:
 for y in [-p,p]:
  xx,yy=cx+x*s,cy+y*s; c.setStrokeColor(muted); c.setLineWidth(1); c.circle(xx,yy,75*s,stroke=1,fill=0); c.setStrokeColor(line); c.setDash(4,3); c.circle(xx,yy,63.5*s,stroke=1,fill=0); c.setDash(); c.line(cx,cy,xx,yy); c.setFillColor(ink); c.circle(xx,yy,3,fill=1,stroke=0)
c.setFillColor(pale); c.setStrokeColor(blue); c.ellipse(cx-75*s,cy-60*s,cx+75*s,cy+60*s,fill=1,stroke=1)
text(cx-39,cy+5,'150 x 120',10,ink,True); text(cx-40,cy-10,'central cover',9,muted)
dim(cx-(p+75)*s,95,cx+(p+75)*s,95,'362.13 overall')
text(45,69,'300 diagonal motor spacing | rotor dia 127 | guard OD 150',9,muted)
text(444,492,'B   SIDE VIEW / CENTRAL STACK',11,ink,True)
s=1.65; ox,oy=629,285
# side silhouette, X horizontal; Z vertical
path=c.beginPath(); pts=[(-75,5),(-75,68),(-61,80),(-42,83),(42,83),(61,80),(75,68),(75,5)]
for i,(x,z) in enumerate(pts): (path.moveTo if i==0 else path.lineTo)(ox+x*s,oy+z*s)
c.setStrokeColor(blue); c.setLineWidth(1); c.drawPath(path)
for x,z,w,h,label in [(-45,10,90,35,'Battery allowance'),(-63.15,52,58.3,18.15,'FC'),(.5,51,65,12,'Pi'),(52.8,20,12.4,24,'Cam'),(-21,-27,42,12,'ESC'),(-63,-24.5,30,15,'Flow'),(-25,-56,50,18,'Payload')]:
 c.setFillColor(pale); c.setStrokeColor(muted); c.rect(ox+x*s,oy+z*s,w*s,h*s,fill=1,stroke=1); text(ox+x*s+3,oy+z*s+max(4,h*s/2-3),label,7,ink)
c.setStrokeColor(muted); c.line(ox-67*s,oy+49*s,ox+67*s,oy+49*s); c.setDash(4,2); c.line(454,oy,802,oy); c.setDash(); text(449,oy+4,'Z=0',8,muted)
dim(ox-75*s,oy+152,ox+75*s,oy+152,'150'); dim(ox+134,oy+5*s,ox+134,oy+83.25*s,'78.25')
text(446,161,'+X forward (right) | +Z up | no wiring / supports shown',9,muted)
box(444,63,368,84,'Design notes'); text(456,107,'Static shell-to-guard plan clearance: 7.83 mm.',10); text(456,90,'Guard rings are envelopes, not approved protection.',10); text(456,73,'Landing gear, structural attachments and cable routing open.',9,muted)
c.showPage(); header(2,'Exploded view and released parts','Editable OpenSCAD and STL geometry included')
# use crop rendered via PIL to maximize artwork
from PIL import Image, ImageChops
im=Image.open(P.parent/'cad/exploded.png').convert('RGB'); bg=Image.new('RGB',im.size,im.getpixel((0,0))); diff=ImageChops.difference(im,bg); bb=diff.point(lambda n: 255 if n>10 else 0).getbbox(); im=im.crop(bb) if bb else im
c.drawImage(ImageReader(im),30,116,width=445,height=365,preserveAspectRatio=True,anchor='c',mask='auto')
text(35,100,'CAD rendering: exploded spacing illustrative only.',9,muted)
text(495,492,'RELEASED FIT-CHECK PARTS',11,ink,True)
for i,(name,dimn,note) in enumerate([('01 / Upper cover','150 x 120 x 78.25','1.2 mm nominal side wall; 40 x 40 camera opening'),('02 / Electronics tray','134 x 54 x 2','Strap slots; structural support design pending'),('03 / Camera carrier','20 x 36 x 31','Universal bench mount; verify real camera geometry'),('04 / Lower trim','140 x 110 x 3','Decorative open ring; not a landing surface')]):
 y=467-i*76; c.setStrokeColor(line); c.line(495,y-52,812,y-52); text(495,y,name,12,ink,True); text(495,y-17,dimn,10,blue,True); text(495,y-34,note,9,muted)
box(495,78,317,80,'Validation boundary'); text(507,119,'4 watertight meshes; shell interference check empty.',9); text(507,103,'958 g design mass budget; 8.49 min modeled hover.',9); text(507,88,'No physical validation or flight qualification.',9,muted)
c.save()
