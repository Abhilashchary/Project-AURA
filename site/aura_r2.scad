// AURA R2 | mm | fit-check only. +X forward, +Y left, +Z up.
// All mounts, covers and shroud surrogates are UNQUALIFIED for flight.
part="assembly"; // [assembly,exploded,cover,lower_trim,upper_tray,camera_carrier,shutter]
$fn=80;
p=300/sqrt(8); prop=127; guard=150; wall=1.2;
module ellipse(rx,ry,h=0.25){scale([rx,ry,1]) cylinder(r=1,h=h);}
module rounded_rect(x,y,r,h){hull(){for(i=[-1,1],j=[-1,1])translate([i*(x/2-r),j*(y/2-r),0])cylinder(r=r,h=h);}}
module rounded_slot(l,w,h){hull(){for(i=[-1,1]) translate([i*(l-w)/2,0,0])cylinder(d=w,h=h,center=true);}}
module outer(){hull(){translate([0,0,5])ellipse(75,60);translate([0,0,68])ellipse(75,60);translate([0,0,80])ellipse(61,48);translate([0,0,83])ellipse(42,31);}}
module inner(){hull(){translate([0,0,3])ellipse(75-wall,60-wall);translate([0,0,67.5])ellipse(75-wall,60-wall);translate([0,0,79])ellipse(60,47);translate([0,0,81.7])ellipse(41,30);}}
module cover(){difference(){outer();inner();
 // camera aperture is oversized bench optical opening; no lens glass modeled
 translate([69,0,32])rotate([0,90,0])rounded_rect(40,40,4,12);
 // cable / power access in rear, open to bottom
 translate([-82,-15,3])cube([17,30,19]);
 // upper vents, spaced away from front lens
 for(y=[-33,33],x=[-30,-15,0,15,30])translate([x,y,72])rounded_slot(12,3,26);
 // side vents
 for(s=[-1,1],x=[-30,-15,0,15,30])translate([x,s*59,20])rotate([90,0,0])rounded_slot(10,3,10);
 // two independent side access holes for removable clip mock-ups
 for(s=[-1,1])translate([0,s*59,10])rotate([90,0,0])cylinder(d=3.4,h=12,center=true);
}}
// Cosmetic lower trim only; open center, never guard or structural frame.
module lower_trim(){difference(){translate([0,0,-5])ellipse(70,55,3);translate([0,0,-6])ellipse(60,45,5);for(s=[-1,1])translate([s*65,0,-3.5])rounded_slot(8,3.4,6);}}
// Upper tray occupies z=49..51. FC and Pi envelopes on top. Strap slots for FC;
// Pi holes omitted pending actual board/harness fit. Tray supports are external.
module upper_tray(){difference(){translate([0,0,49])rounded_rect(134,54,8,2);
 for(x=[-56,-12,12,56],y=[-21,21])translate([x,y,50])rounded_slot(8,3.4,5);
 for(x=[-33,33])translate([x,0,50])rounded_slot(22,6,5);
 for(x=[-62,62])translate([x,0,50])cylinder(d=3.4,h=5,center=true);
}}
// Universal adjustable bench carrier, no fictitious vendor mounting pattern.
module camera_carrier(){difference(){union(){translate([49,-18,17])cube([20,36,2]);translate([66,-18,17])cube([3,36,31]);}translate([64,-13,20])cube([7,26,25]);for(y=[-15,15])translate([57,y,18])rounded_slot(10,3.4,5);}}
// Opaque slide mock-up, hand held in bench; rail retention not yet designed.
module shutter(){translate([76,-18,16])rounded_rect(2,36,0.8,32);}
module box_at(c,d){translate(c)cube(d,center=true);}
module components(ex=0){
 color("#414c59")box_at([0,0,27.5],[90,36,35]); // battery measured envelope pending
 color("#253d4a")box_at([-34,0,61.075+ex/2],[58.3,39,18.15]); // FC Model B
 color("#3c8064")box_at([33,0,57+ex/2],[65,30,12]); // Pi board & connector envelope
 color("#26353e")box_at([59,0,32],[12.4,25,24]); // Camera Module 3 Wide envelope
 color("#455363")box_at([0,0,-21],[42,42,12]); // ESC allowance
 color("#32434a")box_at([-48,0,-17],[30,30,15]); // H-Flow reservation, not vendor exact
 color("#f5c26a")translate([0,0,-32])difference(){cylinder(d=70,h=4);translate([0,0,-1])cylinder(d=45,h=6);}
 color("#485e70")box_at([0,0,-47],[50,36,18]); // closed payload envelope
}
module frame(){for(x=[-p,p],y=[-p,p]){color("#313c49")hull(){translate([0,0,-11])cylinder(d=24,h=5);translate([x,y,-11])cylinder(d=24,h=5);}translate([x,y,0]){color("#353e49")translate([0,0,-15])cylinder(d=29,h=15);color([.15,.6,.85,.25])cylinder(d=prop,h=1);color([.38,.46,.55,.65])difference(){translate([0,0,-8])cylinder(d=guard,h=30);translate([0,0,-9])cylinder(d=140,h=32);}}}}
module assembly(ex=0){frame();components(ex);color("#b1bec8")translate([0,0,-ex/3])lower_trim();color("#8496a8")translate([0,0,ex/2])upper_tray();color("#b1bec8")camera_carrier();color([.88,.92,.96,ex>0?.65:.85])translate([0,0,ex])cover();}
module shell_interference(){intersection(){cover();union(){upper_tray();camera_carrier();box_at([0,0,27.5],[90,36,35]);box_at([-34,0,61.075],[58.3,39,18.15]);box_at([33,0,57],[65,30,12]);box_at([59,0,32],[12.4,25,24]);}}}
if(part=="interference")shell_interference();else if(part=="cover")translate([0,0,-5])cover();else if(part=="lower_trim")translate([0,0,5])lower_trim();else if(part=="upper_tray")translate([0,0,-49])upper_tray();else if(part=="camera_carrier")translate([-49,0,-17])camera_carrier();else if(part=="shutter")translate([-76,0,-16])shutter();else if(part=="exploded")assembly(135);else assembly();
