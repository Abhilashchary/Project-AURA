from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor,white
from reportlab.lib.pagesizes import A4,landscape
from pathlib import Path
import math
W,H=landscape(A4); c=canvas.Canvas(str(Path(__file__).with_name('blueprint.pdf')),pagesize=(W,H))
ink=HexColor('#163044'); grey=HexColor('#60788b'); pale=HexColor('#e1edf2'); blue=HexColor('#22799a')
def text(x,y,s,size=10,bold=False,col=ink):
 c.setFillColor(col);c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);c.drawString(x,y,s)
def page(n,title,subtitle):
 c.setFillColor(ink);c.rect(0,H-82,W,82,fill=1,stroke=0);text(28,H-32,'AURA / R1     ENGINEERING ALPHA',12,True,white);text(28,H-57,title,22,True,white);text(28,H-72,subtitle,9,False,white)
 c.setStrokeColor(grey);c.line(28,43,W-28,43);text(28,27,'REV 0.2  |  07 DEC 2026  |  RESOL  |  NOT FLIGHT-QUALIFIED',9,True);text(W-95,27,f'SHEET {n}/3',9,True)
def ln(x,y,u,v,col=ink):c.setStrokeColor(col);c.line(x,y,u,v)
def rect(x,y,w,h,fill=pale):c.setStrokeColor(ink);c.setFillColor(fill);c.rect(x,y,w,h,stroke=1,fill=1)
def dim(x,y,u,v,label):
 ln(x,y,u,v,blue);a=math.atan2(v-y,u-x)
 for px,py,ang in [(x,y,a),(u,v,a+math.pi)]:
  for d in [-.45,.45]:ln(px,py,px+8*math.cos(ang+d),py+8*math.sin(ang+d),blue)
 if abs(u-x)>abs(v-y):text((x+u)/2-20,(y+v)/2+5,label,9,True,blue)
 else:text((x+u)/2+5,(y+v)/2,label,9,True,blue)
page(1,'General arrangement / top view','All dimensions in mm. Diagrammatic design coordinates; printed scale not guaranteed.')
ox,oy,s=257,290,.96; p=300/math.sqrt(8)
for x in [-p,p]:
 for y in [-p,p]:
  X,Y=ox+x*s,oy+y*s; c.setStrokeColor(ink);c.setLineWidth(8);c.line(ox,oy,X,Y);c.setLineWidth(1);c.setFillColor(white);c.circle(X,Y,75*s,fill=1);c.setStrokeColor(blue);c.setDash(4,3);c.circle(X,Y,63.5*s,fill=0);c.setDash();c.setFillColor(ink);c.circle(X,Y,9,fill=1,stroke=0)
rect(ox-50*s,oy-36*s,100*s,72*s);text(ox-35,oy-4,'DECK',10,True);c.setStrokeColor(blue);c.circle(ox,oy,35*s,fill=0);text(ox+57,oy+5,'+X front',9,True)
left=ox-(p+75)*s;right=ox+(p+75)*s;dim(left,93,right,93,'362.1');ln(left,110,left,88,grey);ln(right,110,right,88,grey)
dim(ox-p*s,480,ox+p*s,480,'212.1');ln(ox-p*s,oy+p*s+75*s,ox-p*s,486,grey);ln(ox+p*s,oy+p*s+75*s,ox+p*s,486,grey)
text(485,473,'REFERENCE GEOMETRY',14,True)
for i,l in enumerate(['Diagonal motor spacing: 300','Motor centers: (+/-106.066, +/-106.066)','Propeller diameter: 127 (5 inch)','Guard envelope: OD 150 / ID 140','Nominal radial prop clearance: 6.5','Adjacent prop tip gap: 85.1','Deck: 100 x 72 x 3','Light annulus: OD 70 / ID 45','Payload: centered below deck']):text(485,447-i*21,l,11)
text(485,231,'IMPORTANT',12,True);text(485,212,'Guard circles are keep-outs, not actual guards.',10);text(485,196,'Use independently qualified full containment.',10);text(485,180,'No structural frame is released for fabrication.',10);text(485,154,'Dashed circles = propeller swept area',10,False,blue);c.showPage()
page(2,'Accessory parts / bench fit-check','Geometry corresponds to the included OpenSCAD source and STL files. Dimensions in mm.')
# deck
text(35,500,'A01 / DECK',13,True);X,Y=45,350;sc=2;rect(X,Y,200,144);c.setFillColor(white);c.setStrokeColor(ink)
for x in [20,180]:
 for y in [20,124]:c.roundRect(X+x-10,Y+y-3.4,20,6.8,3.4,fill=1)
for x in [50,150]:c.roundRect(X+x-16,Y+72-5,32,10,5,fill=1)
dim(X,Y-14,X+200,Y-14,'100');dim(X+210,Y,X+210,Y+144,'72');text(35,316,'4 x 10 x 3.4 slots; centers +/-40, +/-26',9);text(35,302,'2 x 16 x 5 strap slots; thickness 3',9)
text(300,500,'A02 / LED BEZEL',13,True);X,Y=382,415;c.setStrokeColor(ink);c.setFillColor(pale);c.circle(X,Y,70,fill=1);c.setFillColor(white);c.circle(X,Y,45,fill=1)
for a in [0,120,240]:c.circle(X+58*math.cos(math.radians(a)),Y+58*math.sin(math.radians(a)),3.4,fill=1)
text(300,326,'OD 70 / ID 45 / thickness 5',10);text(300,312,'3 x 3.4 holes at radius 29',10)
text(560,500,'A03 / CAMERA PLATE',13,True);rect(565,365,120,96);c.setFillColor(white);c.circle(625,422,25.5,fill=1);c.circle(595,422,4.2,fill=1);c.circle(655,422,4.2,fill=1);text(560,344,'40 wide x 32 high; 3 thick',10);text(560,330,'17 lens opening; verify actual camera',9);text(560,316,'20 deep base; 2 slots, 8 x 3.4',9)
text(35,260,'A04 / PAYLOAD FIT-CHECK CUP',13,True);rect(45,148,150,108);c.setFillColor(white);c.rect(54,157,132,90,fill=1,stroke=1);text(220,227,'50 x 36 x 18 outside',11);text(220,208,'3 mm nominal base and walls',11);text(220,189,'Open cup is not a flight holder.',10);text(220,174,'Use closed pouch with secondary restraint.',10)
text(35,95,'All four parts are dimensional test pieces only. Verify actual hardware, materials, loads, thermal limits and mounting.',10,True);c.showPage()
page(3,'Electrical and software architecture','Functional wiring, not a connector pinout or a PCB production schematic.')
def node(x,y,w,h,t,sub):rect(x,y,w,h);text(x+9,y+h-17,t,11,True);text(x+9,y+10,sub,9)
def arrow(x,y,u,v):ln(x,y,u,v,blue);a=math.atan2(v-y,u-x);ln(u,v,u-8*math.cos(a-.45),v-8*math.sin(a-.45),blue);ln(u,v,u-8*math.cos(a+.45),v-8*math.sin(a+.45),blue)
node(35,433,140,55,'4S LiPo','32.56 Wh nominal');node(220,433,155,55,'Power distribution','Rated after test');arrow(175,460,220,460)
node(425,433,155,55,'4-in-1 ESC','4 motor channels');arrow(375,460,425,460);node(635,433,155,55,'4 motors','Matched 5 inch props');arrow(580,460,635,460)
node(220,325,155,55,'Power module','Regulated FC supply');arrow(298,433,298,380);node(425,325,155,55,'PX4 flight controller','Independent RC control');arrow(375,352,425,352);arrow(502,380,502,433)
node(635,325,155,55,'RC + flow/range','Independent sensors');arrow(635,352,580,352)
node(220,215,155,55,'5 V buck','Protected accessory rail');ln(220,445,197,445,blue);ln(197,445,197,242,blue);arrow(197,242,220,242)
node(425,215,155,55,'Pi + camera','Authenticated snapshot');arrow(375,242,425,242);node(635,215,155,55,'LED module','5 V current-limited');ln(375,225,395,225,blue);ln(395,225,395,195,blue);ln(395,195,710,195,blue);arrow(710,195,710,215)
node(35,104,155,55,'Existing laptop','AI, voice, display');node(220,104,155,55,'Local UI','Camera + notes + model');arrow(190,131,220,131);node(425,104,155,55,'Follow simulator','No physical control');arrow(375,131,425,131);text(35,75,'NO AI-to-flight-controller link in this release. See wiring.csv and vendor manuals before making connections.',11,True);c.save()
